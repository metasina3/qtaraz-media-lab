"""Concept 03: builds, animates and renders the miniature shop. Run with Blender 4.5:

  blender -b -P edit/scene.py -- --out work/frames --width 900 --samples 8 --frames 1-480
  options: --step N (every Nth frame)  --fast (workbench animatic)  --save file.blend

Existing frames are skipped, so an interrupted render resumes. Units: 1 is about 1.25 m of real shop.
Shop pieces live in the space of the lying base ("local"); goods are placed in world space.
"""
import argparse
import json
import math
import random
import sys
import time
from pathlib import Path

import bpy
from mathutils import Euler, Matrix, Quaternion, Vector

HERE = Path(bpy.path.abspath(__file__)).resolve().parent
TEX = HERE / "textures"
FPS, LAST = 24, 480
R = random.Random(3)

# ---------------------------------------------------------------- timing helpers


def clamp(x):
    return max(0.0, min(1.0, x))


def seg(t, a, b, ease="io"):
    u = clamp((t - a) / (b - a))
    if ease == "io":
        return u * u * u * (u * (6 * u - 15) + 10)
    if ease == "out":
        return 1 - (1 - u) ** 3
    if ease == "in":
        return u * u
    if ease == "back":
        c = 1.4
        return 1 + (c + 1) * (u - 1) ** 3 + c * (u - 1) ** 2
    if ease == "drop":  # falls, then one small bounce
        if u < 0.78:
            return (u / 0.78) ** 2.2
        k = (u - 0.78) / 0.22
        return 1 - 0.035 * math.sin(math.pi * k)
    return u


def lerp(a, b, u):
    return a + (b - a) * u


# ---------------------------------------------------------------- materials

MATS = {}


def lin(h):
    h = h.lstrip("#")
    return tuple((c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4) for c in (int(h[i : i + 2], 16) / 255 for i in (0, 2, 4))) + (1.0,)


def mat(name, colour, rough=0.5, metal=0.0, coat=0.0, emit=0.0, bump=None, sheen=0.0, sub=0.0):
    if name in MATS:
        return MATS[name]
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    m.diffuse_color = lin(colour)
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = lin(colour)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    b.inputs["Coat Weight"].default_value = coat
    b.inputs["Coat Roughness"].default_value = 0.08
    b.inputs["Sheen Weight"].default_value = sheen
    if emit:
        b.inputs["Emission Color"].default_value = lin(colour)
        b.inputs["Emission Strength"].default_value = emit
    if bump:
        nt = m.node_tree
        n = nt.nodes.new("ShaderNodeTexNoise")
        n.inputs["Scale"].default_value = bump[0]
        c = nt.nodes.new("ShaderNodeTexCoord")
        nt.links.new(c.outputs["Object"], n.inputs["Vector"])
        k = nt.nodes.new("ShaderNodeBump")
        k.inputs["Strength"].default_value = bump[1]
        k.inputs["Distance"].default_value = 0.02
        nt.links.new(n.outputs["Fac"], k.inputs["Height"])
        nt.links.new(k.outputs["Normal"], b.inputs["Normal"])
    MATS[name] = m
    return m


def planar(nt, scale):
    """Vector (x+y, z) in object space, so one wall texture works on every side of a box."""
    c = nt.nodes.new("ShaderNodeTexCoord")
    s = nt.nodes.new("ShaderNodeSeparateXYZ")
    a = nt.nodes.new("ShaderNodeMath")
    v = nt.nodes.new("ShaderNodeCombineXYZ")
    k = nt.nodes.new("ShaderNodeVectorMath")
    k.operation = "SCALE"
    k.inputs["Scale"].default_value = scale
    nt.links.new(c.outputs["Object"], s.inputs[0])
    nt.links.new(s.outputs[0], a.inputs[0])
    nt.links.new(s.outputs[1], a.inputs[1])
    nt.links.new(a.outputs[0], v.inputs[0])
    nt.links.new(s.outputs[2], v.inputs[1])
    nt.links.new(v.outputs[0], k.inputs[0])
    return k.outputs[0], c, s


def brick_mat():
    m = mat("brick", "#D9BE98", 0.85)
    nt = m.node_tree
    vec, _, _ = planar(nt, 1.0)
    b = nt.nodes.new("ShaderNodeTexBrick")
    b.inputs["Color1"].default_value = lin("#DDBE93")
    b.inputs["Color2"].default_value = lin("#C79F72")
    b.inputs["Mortar"].default_value = lin("#EFE6D6")
    b.inputs["Scale"].default_value = 1.0
    b.inputs["Brick Width"].default_value = 0.23
    b.inputs["Row Height"].default_value = 0.058
    b.inputs["Mortar Size"].default_value = 0.006
    b.inputs["Mortar Smooth"].default_value = 0.2
    nt.links.new(vec, b.inputs["Vector"])
    p = nt.nodes["Principled BSDF"]
    nt.links.new(b.outputs["Color"], p.inputs["Base Color"])
    k = nt.nodes.new("ShaderNodeBump")
    k.invert = True
    k.inputs["Strength"].default_value = 0.7
    k.inputs["Distance"].default_value = 0.012
    nt.links.new(b.outputs["Fac"], k.inputs["Height"])
    nt.links.new(k.outputs["Normal"], p.inputs["Normal"])
    return m


def tile_mat(name, image, scale, coat=0.6):
    m = mat(name, "#2A8E9E", 0.25, coat=coat)
    nt = m.node_tree
    vec, _, _ = planar(nt, scale)
    i = nt.nodes.new("ShaderNodeTexImage")
    i.image = bpy.data.images.load(str(TEX / image), check_existing=True)
    nt.links.new(vec, i.inputs["Vector"])
    nt.links.new(i.outputs["Color"], nt.nodes["Principled BSDF"].inputs["Base Color"])
    return m


def grid_mat(name, a, b, line, size, rough=0.5):
    """Floor tiles in the x, y plane."""
    m = mat(name, a, rough)
    nt = m.node_tree
    c = nt.nodes.new("ShaderNodeTexCoord")
    k = nt.nodes.new("ShaderNodeTexBrick")
    k.offset = 0.0
    for key, v in (("Color1", a), ("Color2", b), ("Mortar", line)):
        k.inputs[key].default_value = lin(v)
    k.inputs["Scale"].default_value = 1.0
    k.inputs["Brick Width"].default_value = size
    k.inputs["Row Height"].default_value = size
    k.inputs["Mortar Size"].default_value = size * 0.05
    nt.links.new(c.outputs["Object"], k.inputs["Vector"])
    p = nt.nodes["Principled BSDF"]
    nt.links.new(k.outputs["Color"], p.inputs["Base Color"])
    b2 = nt.nodes.new("ShaderNodeBump")
    b2.invert = True
    b2.inputs["Strength"].default_value = 0.5
    b2.inputs["Distance"].default_value = 0.01
    nt.links.new(k.outputs["Fac"], b2.inputs["Height"])
    nt.links.new(b2.outputs["Normal"], p.inputs["Normal"])
    return m


def glass_mat(name, tint="#F4FAFF", clear=0.75):
    """Cheap clean glass: see-through plus reflections, no refraction noise."""
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    m.diffuse_color = lin(tint)[:3] + (0.35,)
    nt = m.node_tree
    nt.nodes.clear()
    o = nt.nodes.new("ShaderNodeOutputMaterial")
    t = nt.nodes.new("ShaderNodeBsdfTransparent")
    t.inputs[0].default_value = lin(tint)
    g = nt.nodes.new("ShaderNodeBsdfGlossy")
    g.inputs["Roughness"].default_value = 0.06
    f = nt.nodes.new("ShaderNodeLayerWeight")
    f.inputs["Blend"].default_value = 1 - clear
    x = nt.nodes.new("ShaderNodeMixShader")
    nt.links.new(f.outputs["Facing"], x.inputs[0])
    nt.links.new(t.outputs[0], x.inputs[1])
    nt.links.new(g.outputs[0], x.inputs[2])
    nt.links.new(x.outputs[0], o.inputs[0])
    return m


def materials():
    mat("navy", "#0A1C42", 0.32, coat=0.5)
    mat("lid", "#0A1D45", 0.40, coat=0.25)
    mat("rim", "#0A1B40", 0.24, metal=0.55, coat=0.6)
    mat("blue", "#1C62F2", 0.4, coat=0.3)
    mat("glow", "#3C82FF", 0.4, emit=1.0)
    mat("white", "#F2F2EE", 0.45)
    mat("paper", "#FAFAF7", 0.8)
    mat("ink", "#B4BAC4", 0.8)
    mat("bars", "#101A30", 0.6)
    mat("steel", "#B9C0C8", 0.35, metal=0.9)
    mat("shutter", "#8FA3BC", 0.38, metal=0.6)
    mat("brass", "#C99A3C", 0.24, metal=1.0)
    mat("iron", "#1B2230", 0.45, metal=0.3)
    mat("wood", "#B98754", 0.6, bump=(9, 0.25))
    mat("palewood", "#D8B98C", 0.55, bump=(9, 0.2))
    mat("carton", "#C79B68", 0.8, bump=(40, 0.1))
    mat("tape", "#E3CDA6", 0.35)
    mat("cloth", "#EFE8D8", 0.95, bump=(70, 0.35), sheen=0.3)
    mat("bluecloth", "#164CCB", 0.9)
    mat("pulp", "#A7A79F", 0.95, bump=(60, 0.4))
    mat("egg", "#F1DCC2", 0.45)
    mat("sugar", "#FFFFFF", 0.7, bump=(80, 0.3))
    mat("sugarpaper", "#2348B8", 0.75, bump=(30, 0.15))
    mat("terracotta", "#BE6440", 0.8)
    mat("soil", "#3A2A20", 1.0)
    mat("leaf", "#3E7A3A", 0.6)
    mat("leaf2", "#6C9A45", 0.6)
    mat("petal", "#D8283C", 0.6)
    mat("pome", "#B3202E", 0.38, coat=0.3)
    mat("yellow", "#E9B83A", 0.35, coat=0.3)
    mat("tea", "#A8430E", 0.15, coat=0.8)
    mat("pickle", "#7C9440", 0.3, coat=0.7)
    mat("pickle2", "#B04A2E", 0.3, coat=0.7)
    mat("red", "#C9303A", 0.4, coat=0.3)
    mat("turq", "#1E95A6", 0.3, coat=0.5)
    mat("bark", "#A79F8C", 0.9, bump=(14, 0.6))
    mat("wall", "#F3ECDD", 0.8)
    mat("asphalt", "#50565F", 0.95, bump=(90, 0.5))
    mat("kerb", "#C9C7BF", 0.85, bump=(40, 0.3))
    mat("water", "#2F6E93", 0.08, coat=1.0)
    mat("cooler", "#E4DCC6", 0.5)
    mat("curtain", "#F7F3EA", 0.9)
    mat("bulb", "#FFE2B0", 0.5, emit=9.0)
    mat("pane", "#8FB2C8", 0.08, metal=0.35, coat=1.0)
    mat("enamel", "#143E9C", 0.18, coat=1.0)
    brick_mat()
    tile_mat("tiles", "tile-turquoise.png", 1 / 0.2)
    tile_mat("teatiles", "tile-navy.png", 1 / 0.12, coat=0.3)
    grid_mat("mosaic", "#C9C6BC", "#B7B4AC", "#96948D", 0.17, 0.8)
    grid_mat("shopfloor", "#E9E6DC", "#D9DDE0", "#A9ACAE", 0.21, 0.3)
    MATS["glass"] = glass_mat("glass")


# ---------------------------------------------------------------- geometry


def mesh_obj(name, verts, faces, material, smooth=False, parent=None):
    me = bpy.data.meshes.new(name)
    me.from_pydata(verts, [], faces)
    me.materials.append(MATS[material])
    me.update()
    if smooth:
        me.shade_smooth()
    o = bpy.data.objects.new(name, me)
    bpy.context.collection.objects.link(o)
    if parent:
        o.parent = parent
    return o


def bevel(o, width, segments=2):
    b = o.modifiers.new("b", "BEVEL")
    b.width, b.segments, b.limit_method = width, segments, "ANGLE"
    b.harden_normals = False
    o.data.shade_smooth()
    w = o.modifiers.new("n", "WEIGHTED_NORMAL")
    w.keep_sharp = True
    return o


def box(size, at, material, bev=0.012, parent=None, name="box"):
    """Box resting on z = at.z, centred on x and y."""
    x, y, z = size[0] / 2, size[1] / 2, size[2]
    v = [(sx * x + at[0], sy * y + at[1], k * z + at[2]) for k in (0, 1) for sy in (-1, 1) for sx in (-1, 1)]
    f = [(0, 2, 3, 1), (4, 5, 7, 6), (0, 1, 5, 4), (1, 3, 7, 5), (3, 2, 6, 7), (2, 0, 4, 6)]
    o = mesh_obj(name, v, f, material, parent=parent)
    return bevel(o, bev) if bev else o


def lathe(profile, material, at=(0, 0, 0), n=32, parent=None, squash=1.0):
    v, f = [], []
    for r, z in profile:
        v += [(r * math.cos(i * 2 * math.pi / n) + at[0], r * squash * math.sin(i * 2 * math.pi / n) + at[1], z + at[2]) for i in range(n)]
    for k in range(len(profile) - 1):
        for i in range(n):
            j = (i + 1) % n
            f.append((k * n + i, k * n + j, (k + 1) * n + j, (k + 1) * n + i))
    f.append(tuple(range(n))[::-1])
    f.append(tuple(range((len(profile) - 1) * n, len(profile) * n)))
    o = mesh_obj("lathe", v, f, material, parent=parent)
    o.data.shade_smooth()
    o.data.set_sharp_from_angle(angle=math.radians(38))
    return o


def ball(r, at, material, parent=None, squash=(1, 1, 1), sub=3):
    import bmesh

    bm = bmesh.new()
    bmesh.ops.create_icosphere(bm, subdivisions=sub, radius=r)
    me = bpy.data.meshes.new("ball")
    bm.to_mesh(me)
    bm.free()
    for v in me.vertices:
        v.co = Vector((v.co.x * squash[0] + at[0], v.co.y * squash[1] + at[1], v.co.z * squash[2] + at[2]))
    me.materials.append(MATS[material])
    me.shade_smooth()
    o = bpy.data.objects.new("ball", me)
    bpy.context.collection.objects.link(o)
    o.parent = parent
    return o


def tube(points, r, material, parent=None, cyclic=False, res=3):
    c = bpy.data.curves.new("tube", "CURVE")
    c.dimensions, c.bevel_depth, c.bevel_resolution = "3D", r, res
    s = c.splines.new("POLY")
    s.points.add(len(points) - 1)
    for p, q in zip(s.points, points):
        p.co = (*q, 1)
    s.use_cyclic_u = cyclic
    c.materials.append(MATS[material])
    o = bpy.data.objects.new("tube", c)
    bpy.context.collection.objects.link(o)
    o.parent = parent
    return o


def letters(key, size, depth, material, parent, at):
    """Extruded Persian lettering on a wall facing -y."""
    c = bpy.data.curves.new(key, "CURVE")
    c.dimensions, c.fill_mode, c.extrude = "2D", "BOTH", depth / 2
    c.bevel_depth, c.bevel_resolution = 0.004, 1
    for loop in json.loads((TEX / "lettering.json").read_text(encoding="utf-8"))[key]:
        s = c.splines.new("POLY")
        s.points.add(len(loop) - 1)
        for p, (x, y) in zip(s.points, loop):
            p.co = (x * size, y * size, 0, 1)
        s.use_cyclic_u = True
    c.materials.append(MATS[material])
    o = bpy.data.objects.new(key, c)
    bpy.context.collection.objects.link(o)
    o.parent = parent
    o.location = at
    o.rotation_euler = (math.pi / 2, 0, 0)
    return o


def empty(name, parent=None, at=(0, 0, 0)):
    o = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(o)
    o.parent = parent
    o.location = at
    return o


def round_rect(w, y0, y1, r, n=10):
    pts = []
    for cx, cy, a in ((w / 2 - r, y1 - r, 0), (-w / 2 + r, y1 - r, 90), (-w / 2 + r, y0 + r, 180), (w / 2 - r, y0 + r, 270)):
        pts += [(cx + r * math.cos(math.radians(a + 90 * i / n)), cy + r * math.sin(math.radians(a + 90 * i / n))) for i in range(n + 1)]
    return pts


def join(objs, name):
    """Merge parts (modifiers and curves applied) into one mesh with its origin at the parent."""
    dg = bpy.context.evaluated_depsgraph_get()
    dg.update()
    verts, faces, mats, idx, smooth, sharp = [], [], [], [], [], []
    for o in objs:
        e = o.evaluated_get(dg)
        me = e.to_mesh()
        base, m = len(verts), o.matrix_local if o.parent else o.matrix_world
        slots = []
        for s in o.data.materials:
            if s not in mats:
                mats.append(s)
            slots.append(mats.index(s))
        verts += [m @ v.co for v in me.vertices]
        for p in me.polygons:
            faces.append([base + i for i in p.vertices])
            idx.append(slots[p.material_index] if slots else 0)
            smooth.append(p.use_smooth)
        for ed in me.edges:
            if ed.use_edge_sharp:
                sharp.append(frozenset((base + ed.vertices[0], base + ed.vertices[1])))
        e.to_mesh_clear()
    me = bpy.data.meshes.new(name)
    me.from_pydata(verts, [], faces)
    for m in mats:
        me.materials.append(m)
    me.polygons.foreach_set("material_index", idx)
    me.polygons.foreach_set("use_smooth", smooth)
    me.update()
    sharp = set(sharp)
    for ed in me.edges:
        if frozenset(ed.vertices) in sharp:
            ed.use_edge_sharp = True
    out = bpy.data.objects.new(name, me)
    bpy.context.collection.objects.link(out)
    parent = objs[0].parent
    out.parent = parent
    for o in objs:
        bpy.data.objects.remove(o, do_unlink=True)
    return out


# ---------------------------------------------------------------- goods (origin at base centre)


def sugar_cone():
    a = [lathe([(0.0, 0.0), (0.125, 0.0), (0.135, 0.02), (0.095, 0.36), (0.092, 0.365)], "sugarpaper"),
         lathe([(0.088, 0.34), (0.055, 0.52), (0.04, 0.56), (0.018, 0.58), (0.0, 0.583)], "sugar"),
         tube([(0.118 * math.cos(i * math.pi / 12), 0.118 * math.sin(i * math.pi / 12), 0.15) for i in range(24)], 0.006, "white", cyclic=True)]
    return join(a, "sugar_cone"), 0.58


def tin(label="red", h=0.26, r=0.105):
    a = [lathe([(r * 0.97, 0), (r, 0.008), (r, 0.02), (r * 0.98, 0.026), (r * 0.98, h - 0.026), (r, h - 0.02), (r, h - 0.006), (r * 0.95, h), (r * 0.92, h - 0.01), (0, h - 0.01)], "steel"),
         lathe([(r * 0.985, 0.035), (r * 0.99, 0.036), (r * 0.99, h - 0.036), (r * 0.985, h - 0.035)], label),
         lathe([(r * 0.992, h * 0.36), (r * 0.997, h * 0.36 + 0.001), (r * 0.997, h * 0.62), (r * 0.992, h * 0.62 + 0.001)], "white")]
    return join(a, "tin_" + label), h


def jar(fill="pickle", lid="white"):
    a = [lathe([(0.10, 0.012), (0.108, 0.03), (0.108, 0.21), (0.085, 0.245), (0, 0.245)], fill),
         lathe([(0.108, 0), (0.118, 0.012), (0.118, 0.23), (0.09, 0.275), (0.09, 0.29)], "glass"),
         lathe([(0.098, 0.285), (0.1, 0.287), (0.1, 0.335), (0.094, 0.342), (0, 0.342)], lid)]
    return join(a, "jar_" + fill), 0.342


def bottle():
    a = [lathe([(0.07, 0), (0.078, 0.01), (0.078, 0.25), (0.07, 0.30), (0.03, 0.37), (0.028, 0.40)], "white"),
         lathe([(0.0795, 0.08), (0.08, 0.081), (0.08, 0.2), (0.0795, 0.201)], "blue"),
         lathe([(0.034, 0.395), (0.034, 0.435), (0.03, 0.44), (0, 0.44)], "blue")]
    return join(a, "bottle"), 0.44


def oil_tin():
    a = [box((0.29, 0.2, 0.38), (0, 0, 0), "yellow", 0.014),
         box((0.294, 0.204, 0.13), (0, 0, 0.12), "navy", 0.002),
         box((0.296, 0.206, 0.015), (0, 0, 0.255), "white", 0.001),
         lathe([(0.035, 0), (0.035, 0.035), (0, 0.035)], "red", (0.08, 0, 0.38)),
         tube([(-0.09, 0, 0.375), (-0.09, 0, 0.42), (0.0, 0, 0.42), (0.0, 0, 0.375)], 0.008, "steel")]
    return join(a, "oil_tin"), 0.42


def tea_box():
    a = [box((0.21, 0.13, 0.32), (0, 0, 0), "navy", 0.006),
         box((0.2125, 0.1325, 0.12), (0, 0, 0.1), "teatiles", 0.001),
         box((0.2125, 0.1325, 0.012), (0, 0, 0.26), "brass", 0.001)]
    return join(a, "tea_box"), 0.32


def plain_box(colour="blue", band="white"):
    a = [box((0.19, 0.12, 0.27), (0, 0, 0), colour, 0.006), box((0.1925, 0.1225, 0.09), (0, 0, 0.09), band, 0.001)]
    return join(a, "box_" + colour), 0.27


def rice_sack():
    """Woven sack: boxy, slumped to one side, tied neck with a ruffle."""
    n, m = 48, 30
    v, f = [], []
    for k in range(m + 1):
        u = k / m
        if u < 0.08:
            fat = lerp(0.80, 0.97, (u / 0.08) ** 0.5)
        elif u < 0.68:
            fat = 0.97 + 0.05 * math.sin((u - 0.08) / 0.6 * math.pi)
        elif u < 0.86:
            q = (u - 0.68) / 0.18
            fat = lerp(0.97, 0.27, q * q * (3 - 2 * q))
        else:
            fat = lerp(0.27, 0.50, ((u - 0.86) / 0.14) ** 0.7)
        for i in range(n):
            a = i * 2 * math.pi / n
            c, d = math.cos(a), math.sin(a)
            power = lerp(0.5, 1.0, clamp((u - 0.6) / 0.25))
            sq = lambda q: math.copysign(abs(q) ** power, q)
            wob = 1 + 0.018 * math.sin(4 * a + 9 * u) + 0.014 * math.sin(7 * a - 13 * u)
            wob += clamp((u - 0.6) / 0.2) * 0.09 * math.sin(11 * a)
            lean = 0.025 * u * u
            v.append((0.185 * fat * wob * sq(c) + lean, 0.12 * fat * wob * sq(d), 0.54 * u - 0.012 * abs(c) * clamp(u * 3)))
    for k in range(m):
        for i in range(n):
            f.append((k * n + i, k * n + (i + 1) % n, (k + 1) * n + (i + 1) % n, (k + 1) * n + i))
    f += [tuple(range(n))[::-1], tuple(range(m * n, (m + 1) * n))]
    o = mesh_obj("sack", v, f, "cloth", True)
    o.data.materials.append(MATS["bluecloth"])
    for p in o.data.polygons:
        if p.index < m * n and p.index // n in (4, 6, 7, 8, 10):
            p.material_index = 1
    a = [o, tube([(0.054 * math.cos(i * math.pi / 8) + 0.018, 0.037 * math.sin(i * math.pi / 8), 0.462) for i in range(16)], 0.009, "wood", cyclic=True)]
    return join(a, "rice_sack"), 0.54


def egg_trays():
    a = []
    for k in range(3):
        a.append(box((0.42, 0.34, 0.035), (0, 0, k * 0.05), "pulp", 0.012))
        a += [ball(0.026, (-0.175 + 0.07 * i, y, k * 0.05 + 0.035), "pulp", sub=1) for i in range(6) for y in (-0.165, 0.165)]
    a += [ball(0.031, (-0.175 + 0.07 * i, -0.14 + 0.07 * j, 0.168), "egg", squash=(1, 1, 1.25), sub=2) for i in range(6) for j in range(5)]
    return join(a, "egg_trays"), 0.21


def wood_crate(size, slats, material="wood"):
    x, y, z = size
    a = [box((x, y, 0.015), (0, 0, 0), material, 0.003)]
    for k in range(slats):
        h = z / slats * 0.72
        zz = 0.01 + k * z / slats
        a += [box((x, 0.014, h), (0, s * y / 2, zz), material, 0.003) for s in (-1, 1)]
        a += [box((0.014, y, h), (s * x / 2, 0, zz), material, 0.003) for s in (-1, 1)]
    a += [box((0.025, 0.025, z), (sx * (x / 2 - 0.018), sy * (y / 2 - 0.018), 0), material, 0.003) for sx in (-1, 1) for sy in (-1, 1)]
    return a


def pomegranates():
    a = wood_crate((0.44, 0.32, 0.17), 2, "palewood")
    r = random.Random(5)
    for z, nx, ny in ((0.09, 5, 4), (0.165, 4, 3), (0.225, 3, 2)):
        for i in range(nx):
            for j in range(ny):
                x = (i - (nx - 1) / 2) * 0.085 + r.uniform(-0.006, 0.006)
                y = (j - (ny - 1) / 2) * 0.075 + r.uniform(-0.006, 0.006)
                a.append(ball(0.042, (x, y, z), "pome", squash=(1, 1, 0.94), sub=2))
                a.append(lathe([(0.012, 0), (0.008, 0.010), (0.013, 0.018)], "pome", (x + r.uniform(-0.01, 0.01), y - 0.006, z + 0.034), n=7))
    return join(a, "pomegranates"), 0.27


def bottle_crate():
    a = [box((0.46, 0.34, 0.02), (0, 0, 0), "blue", 0.004)]
    for z in (0.02, 0.12, 0.19):
        a += [box((0.46, 0.016, 0.055), (0, s * 0.165, z), "blue", 0.005) for s in (-1, 1)]
        a += [box((0.016, 0.34, 0.055), (s * 0.224, 0, z), "blue", 0.005) for s in (-1, 1)]
    a += [box((0.03, 0.03, 0.245), (sx * 0.217, sy * 0.157, 0), "blue", 0.005) for sx in (-1, 1) for sy in (-1, 1)]
    for i in range(4):
        for j in range(3):
            x, y = -0.156 + 0.104 * i, -0.1 + 0.1 * j
            a.append(lathe([(0.04, 0.02), (0.042, 0.2), (0.018, 0.29), (0.016, 0.34)], "white" if (i + j) % 2 else "turq", (x, y, 0), n=16))
            a.append(lathe([(0.02, 0.335), (0.02, 0.355), (0, 0.357)], "blue" if (i + j) % 2 else "steel", (x, y, 0), n=12))
    return join(a, "bottle_crate"), 0.355


def carton(w=0.42, d=0.32, h=0.28, name="carton"):
    a = [box((w, d, h), (0, 0, 0), "carton", 0.008), box((0.06, d + 0.003, h + 0.003), (0, 0, -0.001), "tape", 0.001)]
    return join(a, name), h


def balance():
    a = [box((0.34, 0.16, 0.035), (0, 0, 0), "navy", 0.012),
         lathe([(0.03, 0.03), (0.022, 0.05), (0.013, 0.09), (0.012, 0.40), (0.024, 0.43), (0.012, 0.45), (0.018, 0.48), (0, 0.497)], "brass"),
         tube([(-0.25, 0, 0.405), (-0.12, 0, 0.422), (0, 0, 0.414), (0.12, 0, 0.422), (0.25, 0, 0.405)], 0.0095, "brass")]
    for s in (-1, 1):
        x = 0.25 * s
        a.append(lathe([(0.0, 0.105), (0.06, 0.108), (0.1, 0.128), (0.108, 0.142), (0.104, 0.142), (0.095, 0.131), (0.058, 0.113), (0, 0.111)], "brass", (x, 0, 0)))
        for k in range(3):
            g = math.radians(90 + 120 * k)
            a.append(tube([(x, 0, 0.405), (x + 0.103 * math.cos(g), 0.103 * math.sin(g), 0.14)], 0.003, "brass", res=1))
    a += [ball(0.035, (0.25 + dx, dy, 0.145), "pome", sub=2) for dx, dy in ((-0.03, 0), (0.035, 0.025), (0.025, -0.035))]
    for r, x in ((0.028, -0.275), (0.022, -0.215)):
        a.append(lathe([(r, 0.112), (r, 0.112 + r * 1.7), (r * 0.5, 0.114 + r * 1.9), (r * 0.6, 0.114 + r * 2.4), (0, 0.114 + r * 2.5)], "brass", (x, 0, 0), n=20))
    return join(a, "balance"), 0.5


def tea_glass():
    a = [lathe([(0.03, 0.0), (0.085, 0.012), (0.095, 0.022), (0.09, 0.022), (0.03, 0.01)], "white"),
         lathe([(0.0, 0.026), (0.034, 0.028), (0.04, 0.05), (0.027, 0.09), (0.036, 0.13), (0.0, 0.131)], "tea"),
         lathe([(0.032, 0.014), (0.04, 0.026), (0.046, 0.05), (0.032, 0.09), (0.046, 0.155)], "glass")]
    return join(a, "tea_glass"), 0.155


def geranium():
    a = [lathe([(0.07, 0), (0.1, 0.13), (0.112, 0.13), (0.112, 0.165), (0.095, 0.165), (0.09, 0.145), (0, 0.145)], "terracotta")]
    r = random.Random(11)
    for k in range(46):
        g, h, d = r.uniform(0, 6.28), r.uniform(0.16, 0.36), r.uniform(0.02, 0.14)
        a.append(ball(r.uniform(0.028, 0.042), (d * math.cos(g), d * math.sin(g), h), "leaf" if k % 3 else "leaf2", squash=(1, 1, 0.35), sub=1))
    for k in range(9):
        g, d = r.uniform(0, 6.28), r.uniform(0.02, 0.12)
        x, y, z = d * math.cos(g), d * math.sin(g), r.uniform(0.34, 0.45)
        a += [ball(0.02, (x + r.uniform(-0.025, 0.025), y + r.uniform(-0.025, 0.025), z + r.uniform(-0.015, 0.015)), "petal", sub=1) for _ in range(6)]
    return join(a, "geranium"), 0.45


def barcode():
    a = [box((0.86, 0.09, 0.56), (0, 0, 0), "white", 0.03)]
    r = random.Random(21)
    x = -0.35
    while x < 0.34:
        w = r.choice((0.012, 0.012, 0.022, 0.034))
        a.append(box((w, 0.02, 0.40), (x + w / 2, -0.048, 0.08), "bars", 0.002))
        x += w + r.choice((0.012, 0.018, 0.026))
    a.append(box((0.88, 0.05, 0.03), (0, 0.01, -0.012), "blue", 0.01))
    return join(a, "barcode"), 0.56


def receipt(seed):
    w, h, n = 0.36, 0.78, 26
    teeth = 9
    curve = lambda u: 0.05 * math.sin(u * 3.0 + seed) + 0.16 * max(0, u - 0.72) ** 1.6 * 4
    v, f = [], []
    cols = teeth * 2
    for k in range(n + 1):
        for i in range(cols + 1):
            z = h * k / n
            if k == 0:
                z = 0.022 * (i % 2)
            v.append((-w / 2 + w * i / cols, curve(z / h), z))
    for k in range(n):
        for i in range(cols):
            q = k * (cols + 1) + i
            f.append((q, q + 1, q + cols + 2, q + cols + 1))
    o = mesh_obj("receipt", v, f, "paper", True)
    s = o.modifiers.new("t", "SOLIDIFY")
    s.thickness, s.offset = 0.008, 0
    a = [o]
    for k, (z, l, x0) in enumerate(((0.6, 0.18, -0.09), (0.52, 0.26, -0.13), (0.45, 0.26, -0.13), (0.38, 0.2, -0.13), (0.31, 0.26, -0.13), (0.2, 0.12, 0.01))):
        a.append(mesh_obj("l", [(x0, curve(z / h) - 0.0055, z), (x0 + l, curve(z / h) - 0.0055, z), (x0 + l, curve((z + 0.022) / h) - 0.0055, z + 0.022), (x0, curve((z + 0.022) / h) - 0.0055, z + 0.022)], [(0, 1, 2, 3)], "ink"))
    return join(a, f"receipt{seed}"), h


def shelf_board(row):
    a = [box((2.46, 0.42, 0.05), (0, 0, 0), "palewood", 0.01), box((2.46, 0.02, 0.07), (0, -0.215, -0.01), "blue", 0.006)]
    return join(a, "shelf" + row), 0.05


def cooler():
    a = [box((0.55, 0.45, 0.42), (0, 0, 0.05), "cooler", 0.02)]
    for k in range(7):
        a.append(box((0.45, 0.02, 0.022), (0, -0.23, 0.11 + k * 0.045), "steel", 0.004))
        a.append(box((0.02, 0.36, 0.022), (0.28, 0, 0.11 + k * 0.045), "steel", 0.004))
    a += [box((0.04, 0.04, 0.05), (sx * 0.22, sy * 0.17, 0), "iron", 0.004) for sx in (-1, 1) for sy in (-1, 1)]
    return join(a, "cooler"), 0.47


def striped_ball():
    o = ball(0.13, (0, 0, 0.13), "white", sub=4)
    o.data.materials.append(MATS["red"])
    for p in o.data.polygons:
        if int((math.atan2(p.center.y, p.center.x) / math.pi + 1) * 4) % 2:
            p.material_index = 1
    return join([o], "ball"), 0.26


# ---------------------------------------------------------------- shop and frame

W, DEPTH, HINGE = 2.66, 1.4, 0.36  # building width, depth, height of the lid when folded
Y0, Y1 = -4.5, 1.44  # inside of the frame, in local y
RIM, RIMH = 0.13, 0.55
GROUND = 0.50
SHIFT = 1.5


def awning(parent, w, reach, drop, n=11, name="awning"):
    """Striped fabric hanging from the parent's origin towards -y, with a scalloped edge."""
    a = []
    sw = w / n
    for i in range(n):
        x0 = -w / 2 + i * sw
        rows = 7
        v, f = [], []
        for k in range(rows + 1):
            u = k / rows
            y, z = -reach * u, -drop * u - 0.05 * math.sin(math.pi * u)
            v += [(x0, y, z), (x0 + sw, y, z)]
        for k in range(rows):
            f.append((2 * k, 2 * k + 1, 2 * k + 3, 2 * k + 2))
        base = len(v)
        m = 8
        for j in range(m + 1):
            v.append((x0 + sw * j / m, -reach - 0.004, -drop))
            v.append((x0 + sw * j / m, -reach - 0.004, -drop - 0.07 - 0.06 * math.sin(math.pi * j / m)))
        for j in range(m):
            f.append((base + 2 * j, base + 2 * j + 1, base + 2 * j + 3, base + 2 * j + 2))
        o = mesh_obj("stripe", v, f, "bluecloth" if i % 2 == 0 else "curtain", True, parent)
        s = o.modifiers.new("t", "SOLIDIFY")
        s.thickness = 0.012
        a.append(o)
    a.append(tube([(-w / 2, -reach, -drop), (w / 2, -reach, -drop)], 0.014, "steel", parent))
    return join(a, name)


def build_shop():
    P = {}
    phone = P["phone"] = empty("PHONE")

    # Frame: a rounded tray. The shop stands in it; standing up it is the phone-shaped frame.
    outer, inner = round_rect(W + 0.08 + 2 * RIM, Y0 - RIM, Y1 + RIM, 0.46), round_rect(W + 0.08, Y0, Y1, 0.34)
    n = len(outer)
    v = [(x, y, 0) for x, y in outer] + [(x, y, RIMH) for x, y in outer] + [(x, y, RIMH) for x, y in inner] + [(x, y, 0.06) for x, y in inner]
    f = [tuple(range(n))[::-1], tuple(range(3 * n, 4 * n))]
    for k in range(3):
        f += [(k * n + i, k * n + (i + 1) % n, (k + 1) * n + (i + 1) % n, (k + 1) * n + i) for i in range(n)]
    bevel(mesh_obj("frame", v, f, "rim", parent=phone), 0.03, 3)
    g = round_rect(W + 0.08 + RIM, Y0 - RIM / 2, Y1 + RIM / 2, 0.40)
    tube([(x, y, RIMH) for x, y in g], 0.013, "glow", phone, cyclic=True)
    side = W / 2 + 0.04 + RIM
    for s, y, l in ((1, -0.35, 0.6), (-1, 0.0, 0.42), (-1, -0.55, 0.42)):
        box((0.05, l, 0.12), (s * (side + 0.012), y, 0.21), "rim", 0.02, phone)

    # Ground: mosaic pavement, water channel with a small bridge, kerb and a strip of street.
    g = P["ground"] = empty("GROUND", phone)
    w = W + 0.06
    parts = [box((w - 0.02, 2.55, 0.12), (0, -1.275, GROUND - 0.12), "mosaic", 0.008, g),
             box((w - 0.02, 0.09, 0.14), (0, -2.6, GROUND - 0.13), "kerb", 0.012, g),
             box((w - 0.04, 0.34, 0.02), (0, -2.81, GROUND - 0.13), "water", 0, g),
             box((w - 0.02, 0.09, 0.14), (0, -3.02, GROUND - 0.13), "kerb", 0.012, g),
             box((w - 0.02, 1.38, 0.10), (0, -3.76, GROUND - 0.13), "asphalt", 0.008, g),
             box((w - 0.02, DEPTH, 0.12), (0, DEPTH / 2, GROUND - 0.10), "shopfloor", 0.004, g)]
    parts += [box((0.86, 0.045, 0.03), (0.35, -2.99 + 0.06 * i, GROUND - 0.005), "steel", 0.006, g) for i in range(7)]
    for i in range(6):
        box((0.24, 0.92, 0.004), (-1.12 + i * 0.448, -3.74, GROUND - 0.03), "white", 0, g)
    del parts

    # Façade
    F = P["facade"] = empty("FACADE", phone, (0, 0, 0.1))
    k = lambda z: z - 0.1  # façade parts are written in local z
    H = 4.52
    for s in (-1, 1):
        box((0.23, 0.1, k(2.34)), (s * (W / 2 - 0.115), 0.05, 0), "brick", 0.006, F)
        box((0.235, 0.012, 0.62), (s * (W / 2 - 0.115), -0.006, k(GROUND) + 0.04), "tiles", 0.002, F)
        box((0.25, 0.03, 0.035), (s * (W / 2 - 0.115), -0.012, k(GROUND) + 0.66), "white", 0.006, F)
    box((W, 0.1, 3.18 - 2.34), (0, 0.05, k(2.34)), "brick", 0.004, F)
    box((W, 0.1, H - 4.08), (0, 0.05, k(4.08)), "brick", 0.004, F)
    for x, ww in ((-1.13, 0.40), (0, 0.42), (1.13, 0.40)):
        box((ww, 0.1, 0.9), (x, 0.05, k(3.18)), "brick", 0.004, F)
    box((W + 0.01, 0.014, 0.2), (0, -0.007, k(4.18)), "tiles", 0.002, F)
    for z in (4.16, 4.38):
        box((W + 0.03, 0.03, 0.03), (0, -0.012, k(z)), "white", 0.006, F)
    fold = P["features"] = empty("FEATURES", F)  # everything that sticks out folds flat first
    for s in (-1, 1):
        x = s * 0.57
        box((0.72, 0.012, 0.9), (x, 0.075, k(3.18)), "pane", 0, F)
        for cx in (-0.2, 0.2):
            box((0.27, 0.01, 0.84), (x + cx, 0.066, k(3.2)), "curtain", 0, F)
        for a, b in (((0.04, 0.05, 0.9), (-0.34, 0)), ((0.04, 0.05, 0.9), (0.34, 0)), ((0.03, 0.045, 0.9), (0, 0))):
            box(a, (x + b[0], 0.03, k(3.18)), "white", 0.006, F)
        for z in (3.16, 3.72, 4.05):
            box((0.72, 0.05, 0.035), (x, 0.03, k(z)), "white", 0.006, F)
        box((0.82, 0.24, 0.04), (x, -0.11, k(3.12)), "kerb", 0.008, fold)
        for i in range(12):
            tube([(x - 0.39 + i * 0.078 * 0.91, -0.215, k(3.16)), (x - 0.39 + i * 0.078 * 0.91, -0.215, k(3.42))], 0.006, "iron", fold, res=1)
        tube([(x - 0.39, 0, k(3.42)), (x - 0.39, -0.215, k(3.42)), (x + 0.39, -0.215, k(3.42)), (x + 0.39, 0, k(3.42))], 0.011, "iron", fold)
        for dx in (-0.24, 0.02, 0.26):
            o, _ = geranium()
            o.parent, o.location, o.scale = fold, (x + dx, -0.11, k(3.16)), (0.72,) * 3
            o.rotation_euler.z = dx * 9 + s
    # Sign, shutter box and rolled shutter, blue enamel house plate
    box((W - 0.06, 0.09, 0.56), (0, -0.045, k(2.46)), "navy", 0.014, fold)
    box((W - 0.02, 0.1, 0.03), (0, -0.05, k(2.44)), "steel", 0.006, fold)
    box((W - 0.02, 0.1, 0.03), (0, -0.05, k(3.02)), "steel", 0.006, fold)
    letters("sign", 0.56, 0.05, "white", fold, (0, -0.118, k(2.665)))
    box((W - 0.44, 0.09, 0.14), (0, 0.055, k(2.22)), "shutter", 0.01, F)
    for i in range(3):
        tube([(-W / 2 + 0.24, 0.04, k(2.2 - i * 0.045)), (W / 2 - 0.24, 0.04, k(2.2 - i * 0.045))], 0.024, "shutter", F)
    box((0.17, 0.014, 0.13), (W / 2 - 0.115, -0.008, k(1.72)), "enamel", 0.006, F)
    letters("plate", 0.10, 0.006, "white", F, (W / 2 - 0.115, -0.018, k(1.75)))
    aw = P["awning"] = empty("AWNING", F, (0, -0.03, k(2.42)))
    awning(aw, W - 0.02, 0.72, 0.3)

    # Back wall (its outer face becomes the front of the frame), side walls, roof
    B = P["back"] = empty("BACK", phone, (0, DEPTH, HINGE))
    BH = 4.2
    pts = round_rect(W, 0, BH + 1, 0.30)
    prof = [(x, z) for x, z in pts if z < BH / 2]
    prof = [(W / 2, BH), (-W / 2, BH)] + prof
    prof.sort(key=lambda p: math.atan2(p[1] - BH / 2, p[0]))
    m = len(prof)

    def slab(outline, t, material, parent, inner=None):
        """Panel in the x, z plane with its outer face on y = 0 and thickness towards -y."""
        q = len(outline)
        vv = [(x, 0, z) for x, z in outline] + [(x, -t, z) for x, z in outline]
        ff = [tuple(range(q))[::-1], tuple(range(q, 2 * q))] + [(i, (i + 1) % q, q + (i + 1) % q, q + i) for i in range(q)]
        o = mesh_obj("slab", vv, ff, material, parent=parent)
        if inner:
            o.data.materials.append(MATS[inner])
            o.data.polygons[1].material_index = 1
        o.data.update()
        return o

    del m
    slab(prof, 0.08, "lid", B, "wall")
    for s in (-1, 1):
        S = P["side%d" % s] = empty("SIDE", B, (s * W / 2, -0.08, 0))
        box((0.05, 1.21, BH - 0.06), (-s * 0.025, -0.605, 0.0), "brick", 0.004, S)
        box((0.008, 1.19, BH - 0.1), (-s * 0.053, -0.605, 0.02), "wall", 0, S)
        box((0.012, 1.2, 0.62), (s * 0.002, -0.605, GROUND - HINGE + 0.04), "tiles", 0.002, S)
        for z in (3.82, 4.02):
            box((0.03, 1.21, 0.03), (s * 0.006, -0.605, z), "white", 0.006, S)
        box((0.012, 1.2, 0.18), (s * 0.002, -0.605, 3.84), "tiles", 0.002, S)
    roof = P["roof"] = empty("ROOF", B, (0, 0, BH))
    RL = -(Y0 + 0.0) - (BH - DEPTH) - 0.02
    top = [(x, z) for x, z in round_rect(W, -1, RL, 0.30) if z > RL / 2]
    top = [(-W / 2, 0), (W / 2, 0)] + top
    top.sort(key=lambda p: math.atan2(p[1] - RL / 2, p[0]))
    slab(top, 0.07, "lid", roof, "wall")
    # Earpiece slot: the only detail on the blank face
    box((0.46, 0.02, 0.05), (0, 0.0, 0.17), "bars", 0.008, B)

    # Counter and lamps inside
    c = P["counter"] = empty("COUNTER", phone)
    box((1.05, 0.34, 0.5), (0.62, 0.42, GROUND), "wall", 0.012, c)
    box((1.052, 0.012, 0.3), (0.62, 0.245, GROUND + 0.1), "tiles", 0.002, c)
    box((1.12, 0.4, 0.035), (0.62, 0.42, GROUND + 0.5), "palewood", 0.01, c)
    lamps = P["lamps"] = empty("LAMPS", phone, (0, 0, 2.3))
    for x in (-0.7, 0.05, 0.8):
        tube([(x, 0.5, 0.2), (x, 0.5, -0.12)], 0.005, "iron", lamps, res=1)
        lathe([(0.02, -0.1), (0.075, -0.16), (0.078, -0.165)], "blue", (x, 0.5, 0), parent=lamps, n=20)
        ball(0.036, (x, 0.5, -0.165), "bulb", lamps, sub=2)

    # Young plane tree beside the water channel
    t = P["tree"] = empty("TREE", phone, (-1.02, -2.25, GROUND))
    tube([(0, 0, 0), (0.02, 0, 0.6), (-0.01, 0.02, 1.2), (0.03, 0.01, 1.75)], 0.045, "bark", t)
    for a, z, l in ((0.3, 1.2, 0.42), (2.4, 1.3, 0.4), (4.4, 1.4, 0.36), (1.4, 1.55, 0.3), (3.4, 1.6, 0.3)):
        tube([(0, 0, z), (l * math.cos(a), l * math.sin(a), z + 0.42)], 0.017, "bark", t, res=1)
    lathe([(0.21, 0.0), (0.21, 0.012), (0, 0.013)], "soil", (0, 0, 0), parent=t, n=24)
    r = random.Random(9)
    leaf = [(0, 0), (0.3, 0.12), (0.62, -0.02), (0.5, 0.32), (0.72, 0.62), (0.38, 0.62), (0, 1.05), (-0.38, 0.62), (-0.72, 0.62), (-0.5, 0.32), (-0.62, -0.02), (-0.3, 0.12)]
    for mname, count in (("leaf", 170), ("leaf2", 130)):
        v, f = [], []
        for _ in range(count):
            d = Vector((r.gauss(0, 1), r.gauss(0, 1), r.gauss(0, 0.9))).normalized() * (r.random() ** 0.4)
            c0 = Vector((d.x * 0.5, d.y * 0.5, 1.85 + d.z * 0.55))
            q = Euler((r.uniform(-1.0, 1.0), r.uniform(-0.8, 0.8), r.uniform(0, 6.28))).to_matrix()
            size, b = r.uniform(0.11, 0.17), len(v)
            v += [tuple(c0 + q @ (Vector((x, y - 0.5, 0.10 * abs(x))) * size)) for x, y in leaf]
            f.append(tuple(range(b, b + len(leaf))))
        mesh_obj("leaves", v, f, mname, parent=t)

    # The awning that opens over the finished frame
    e = P["awning2"] = empty("AWNING2", phone, (0, Y1 - 0.1, RIMH))
    e.rotation_euler = (-math.pi / 2, 0, 0)
    e2 = P["awning2pivot"] = empty("AWNING2P", e)
    awning(e2, W + 0.30, 0.62, 0.42, name="awning2")
    return P


# ---------------------------------------------------------------- choreography


def phone_state(t):
    """Angle, pivot world position of the frame's lower edge, hover height."""
    a = 90 * seg(t, 2.78, 3.85, "io")
    a += 3.0 * math.sin(math.pi * clamp((t - 3.65) / 0.55)) * (1 if t < 4.2 else 0)
    y = lerp(Y0 - RIM + SHIFT, 0.25, seg(t, 2.78, 3.85))
    hover = 0.42 * seg(t, 2.95, 4.1) * (1 - seg(t, 15.55, 16.15, "in"))
    if 4.0 < t < 15.55:
        hover += 0.03 * math.sin((t - 4.0) * 1.3) * seg(t, 4.0, 5.0) * (1 - seg(t, 14.6, 15.5))
    return math.radians(a), y, hover


def phone_matrix(t):
    a, y, h = phone_state(t)
    return Matrix.Translation((0, y, h)) @ Matrix.Rotation(a, 4, "X") @ Matrix.Translation((0, -(Y0 - RIM), 0))


CENTRE = Vector((0, -0.1, 3.45))


def spin(t):
    """Accumulated orbit angle in degrees; the ring eases to a stop as the pieces dock."""
    out, dt = 0.0, 1 / 48
    k = 0.0
    while k < t:
        out += dt * lerp(12, 36, seg(k, 3.0, 4.3)) * (1 - 0.75 * seg(k, 9.0, 13.5))
        k += dt
    return out


SPIN = [spin(i / FPS) for i in range(LAST + 2)]


def near(a, b):
    """Angle a in degrees, moved by whole turns to be closest to b."""
    return a - 360 * round((a - b) / 360)


class Item:
    def __init__(self, obj, height, home, home_rot, s0, ring, dock, s1, launch, land, rot1=0.0, face=False, flight=1.9, wait=None):
        self.flight, self.wait = flight, wait
        self.obj, self.h, self.home, self.home_rot = obj, height, Vector(home) + Vector((0, SHIFT, 0)), home_rot
        self.s0, self.ring, self.dock, self.s1, self.launch, self.land, self.rot1, self.face = s0, ring, dock, s1, launch - 0.14, land, rot1, face

    def orbit(self, t, f):
        """Position as (angle, radius, height) about the frame's centre, plus rotation."""
        a0, rad, dz, tilt = self.ring
        a = a0 + SPIN[f]
        z = dz + rad * math.sin(math.radians(a)) * math.sin(math.radians(tilt))
        wait = 1 - seg(t, 3.45, 4.75)  # hover beside the shop, clear of the falling walls, then join the ring
        if wait:
            w = Vector(self.wait) - CENTRE
            aw = near(math.degrees(math.atan2(w.y, w.x)), a0 + 30)
            a, rad, z = lerp(a, aw, wait), lerp(rad, w.xy.length, wait), lerp(z, w.z, wait)
        return a, rad, z + 0.06 * math.sin(t * 1.5 + a0)

    def turn(self, t, a):
        a0 = self.ring[0]
        spin_z = math.radians(a) + math.pi / 2 if self.face else math.radians(a0 * 3) + t * 0.9
        return Euler((0.10 * math.sin(t * 1.1 + a0), 0.12 * math.sin(t * 0.9 + a0 * 2), spin_z)).to_quaternion()

    def pose(self, t, f):
        a, rad, z = self.orbit(t, f)
        s = lerp(self.s0, self.s1, 0.25 * seg(t, self.launch + 0.2, 2.6) + 0.75 * seg(t, 3.0, 4.4))
        # Docking: swing round the outside to a point in front of the place, then slide straight in
        w = seg(t, self.land - 2.0, self.land - 0.5)
        if w > 0:
            x, v, out = self.dock
            _, y, hv = phone_state(t)
            goal = Vector((x, y - HINGE - out, RIM + v + hv)) if v is not None else Vector((x, y - HINGE - out, 0.0))
            stage = goal + Vector((0, -1.05, 0.30 + self.h * s / 2)) - CENTRE
            ag = near(math.degrees(math.atan2(stage.y, stage.x)), a)
            a, rad, z = lerp(a, ag, w), lerp(rad, stage.xy.length, w) + 0.25 * math.sin(math.pi * w), lerp(z, stage.z, w)
        q = self.turn(t, a)
        if w > 0:
            q = q.slerp(Euler((0, 0, self.rot1)).to_quaternion(), seg(t, self.land - 1.5, self.land - 0.45))
        p = CENTRE + Vector((rad * math.cos(math.radians(a)), rad * math.sin(math.radians(a)), z)) - q @ Vector((0, 0, self.h * s / 2))
        if w > 0:
            p = p.lerp(goal + Vector((0, 0, 0.12 * (1 - seg(t, self.land - 0.2, self.land, "in")))), seg(t, self.land - 0.65, self.land - 0.08))
        if self.obj.name in DETOUR:
            p = p + Vector(DETOUR[self.obj.name]) * (seg(t, 9.25, 10.1) * (1 - seg(t, self.land - 0.95, self.land - 0.12)))
        u = seg(t, self.launch, self.launch + self.flight)
        if u < 1:
            p0 = self.home
            inside = p0.y > SHIFT
            p1 = p0 + (Vector((0, -2.5, 0.12 if p0.z < 1.0 or p0.y > SHIFT + 0.9 else 0.3)) if inside else Vector((0, -0.4, 1.7)))
            p2 = Vector((p.x * (0.5 if self.face else 1.1), min(p.y, 0) - 1.2, p.z + (0.2 if inside else 0.8)))
            v = 1 - u
            p = p0 * v**3 + p1 * 3 * v * v * u + p2 * 3 * v * u * u + p * u**3
            q0 = Euler((0, 0, self.home_rot)).to_quaternion()
            q = q0.slerp(q, clamp((u - 0.35) / 0.65) if inside else u)
            if not self.face:
                q = q @ Quaternion((0.3, 0.2, 1), 1.6 * math.sin(math.pi * u))
        return p, q, s


# Order round the ring, starting front right; the first seven wait right of the shop
GOODS_RING = ["rice_sack", "jar_pickle", "bottle_crate", "carton_small", "oil_tin", "pomegranates", "egg_trays",
              "tea_glass", "tin_red", "tea_box", "carton", "sugar_cone", "balance", "bottle"]
WAIT = {
    "rice_sack": (2.2, -2.6, 1.3), "oil_tin": (2.35, -0.9, 4.35), "bottle_crate": (2.3, -1.9, 2.55), "pomegranates": (2.35, -0.4, 3.25),
    "jar_pickle": (2.3, -2.4, 3.75), "egg_trays": (2.4, -0.2, 2.2), "carton_small": (2.3, -1.2, 1.35), "balance": (-2.3, -0.4, 3.5),
    "tea_box": (-2.2, 0.9, 2.65), "sugar_cone": (-2.35, 0.2, 4.45), "tin_red": (-2.2, 1.6, 3.6), "bottle": (-2.3, -0.9, 2.35),
    "carton": (-2.3, 0.6, 1.35), "tea_glass": (-2.15, 1.7, 4.7), "barcode": (-2.25, -1.25, 1.15), "receipt1": (2.35, -2.9, 4.9),
    "receipt2": (-2.2, 1.9, 1.9), "receipt3": (-2.5, -0.7, 5.0), "shelfgoods": (-2.3, 0.9, 5.45), "shelfsale": (2.35, -0.5, 0.7),
    "shelfstock": (2.45, -1.2, 5.25)}

# Offsets that keep pieces from passing through each other while they dock
DETOUR = {
    "jar_pickle": (-0.47, -0.88, 0.66), "oil_tin": (0.35, 0.26, 0.94), "rice_sack": (0.33, -0.72, 0.06), "egg_trays": (0.04, 0.12, -0.26),
    "sugar_cone": (0.1, -0.41, 0.37), "bottle_crate": (-0.12, -0.68, 0.54), "carton_small": (-0.62, -1.47, -0.68), "receipt1": (0.23, -0.74, 0.18),
    "tea_glass": (-0.18, -0.17, -0.86), "pomegranates": (-0.36, 0.48, 0.62), "shelfstock": (0.05, -0.11, 0.05), "bottle": (0.08, -0.02, 0.08),
    "tin_red": (-0.03, 0.1, -0.2), "balance": (-0.38, 0.3, 0.05), "barcode": (-0.2, -0.05, -0.13),
    "receipt2": (0.2, 0.05, 0.05)}


def build_items():
    items = []
    fill = []

    def add(made, home, rot, ring, dock, s1, launch, land, rot1=0.0, s0=1.0, face=False, flight=1.7):
        ring = (GOODS_RING.index(made[0].name) * 180 / 7 - 77, 2.45, 0, 15) if made[0].name in GOODS_RING else ring
        items.append(Item(made[0], made[1], home, rot, s0, ring, dock, s1, launch, land, rot1, face, flight, WAIT[made[0].name]))

    G = GROUND
    shelf_y, levels = DEPTH - 0.31, (G + 0.24, G + 0.70, G + 1.16)
    rows = {"goods": 3.98, "sale": 2.17, "stock": 0.30}
    out = 0.31
    # Shelves: they carry the shop's goods, orbit as abstract shelf blocks, then dock on the frame.
    for i, (row, land, ring) in enumerate((("goods", 10.75, (172, 2.35, 1.35, 0)), ("sale", 11.75, (-12, 2.35, -2.2, 0)), ("stock", 12.75, (14, 2.35, 1.9, 0)))):
        add(shelf_board(row), (0, shelf_y, levels[2 - i] - 0.05), 0, ring, (0, rows[row] - 0.05, 0.22), 1.0, 1.50 + 0.05 * i, land, face=True, flight=1.35)
    top = [
        # made, home, dock x, dock out, scale, launch
        (oil_tin(), (-1.0, -0.42, G), -0.98, 0.24, 1.75, 0.62),
        (jar("pickle"), (-0.62, shelf_y, levels[1]), -0.50, 0.24, 1.75, 0.50),
        (sugar_cone(), (-0.72, -0.42, G), -0.05, 0.24, 1.75, 0.46),
        (tea_box(), (0.1, shelf_y, levels[1]), 0.40, 0.24, 1.75, 0.55),
        (tin("red"), (0.62, shelf_y, levels[2]), 0.79, 0.24, 1.6, 0.66),
        (bottle(), (0.95, shelf_y, levels[1]), 1.11, 0.24, 1.75, 0.58),
    ]
    for i, (made, home, x, o, s, la) in enumerate(top):
        add(made, home, 0, (i * 26 + 5, 2.45, 0, 15), (x, rows["goods"], o), s, la, 11.1 + 0.13 * i)
    middle = [
        (balance(), (0.55, 0.42, G + 0.535), -0.50, 0.22, 1.5, 0.52, 0.0, (165, 2.45, 0, 15), False),
        (barcode(), (-0.25, 0.7, G), 0.43, 0.38, 0.86, 0.60, 0.0, (203, 2.3, -2.1, 0), True),
        (receipt(1), (0.3, 0.74, G), 1.08, 0.38, 1.05, 0.56, -0.14, (330, 2.3, 1.7, 0), True),
        (receipt(2), (0.55, 0.74, G), 0.82, 0.24, 1.3, 0.62, 0.08, (150, 2.3, -2.0, 0), True),
        (receipt(3), (-0.52, 0.72, G), 0.32, 0.21, 1.3, 0.66, -0.06, (222, 2.35, 1.8, 0), True),
        (tea_glass(), (0.98, 0.36, G + 0.535), -1.06, 0.42, 2.3, 0.58, 0.0, (187, 2.45, 0, 15), False),
    ]
    for i, (made, home, x, o, s, la, rz, ring, face) in enumerate(middle):  # the receipts at the back land first
        add(made, home, 0, ring, (x, rows["sale"], o), s, la, 12.1 + 0.13 * (0, 3, 4, 1, 2, 5)[i], rz, face=face, s0=1.0 if i in (0, 5) else 0.55)
    stock = [
        (carton(), (-0.95, 0.68, G), (-0.84, rows["stock"], 0.30), 1.7, 0.60, 0.0, (207, 2.45, 0, 15)),
        (carton(0.36, 0.28, 0.24, "carton_small"), (-0.95, 0.68, G + 0.28), (-0.86, rows["stock"] + 0.28 * 1.7, 0.30), 1.6, 0.50, 0.10, (232, 2.45, 0, 15)),
        (rice_sack(), (-1.02, -0.95, G), (0.80, rows["stock"], 0.24), 1.9, 0.70, 0.0, (258, 2.45, 0, 15)),
        (egg_trays(), (1.02, -0.45, G + 0.17), (0.04, rows["stock"], 0.32), 1.65, 0.52, 0.0, (285, 2.45, 0, 15)),
        (pomegranates(), (0.55, -0.5, G + 0.17), (-1.95, None, 0.75), 1.85, 0.60, 0.35, (310, 2.45, 0, 15)),
        (bottle_crate(), (1.0, -1.05, G), (1.98, None, 0.70), 1.85, 0.84, -0.3, (335, 2.45, 0, 15)),
    ]
    for i, (made, home, dock, s, la, rz, ring) in enumerate(stock):
        add(made, home, 0, ring, dock, s, la, 13.1 + 0.16 * i + (1.0 if dock[1] is None else 0), rz)

    # Small stock that bursts out of the shop and shrinks away
    protos = [tin("blue"), tin("yellow"), jar("pickle2", "blue"), plain_box("blue"), plain_box("white", "turq"), tea_box(), bottle(), tin("red"), jar("pickle"), plain_box("yellow", "navy")]
    taken = {(1, -0.62), (1, 0.1), (2, 0.62), (1, 0.95)}
    n = 0
    for l, z in enumerate(levels):
        for i in range(10):
            x = -1.13 + i * 0.251
            if any(k == l and abs(x - tx) < 0.18 for k, tx in taken):
                continue
            src = protos[(i * 3 + l * 4 + (i // 4)) % len(protos)]
            o = bpy.data.objects.new("fill", src[0].data)
            bpy.context.collection.objects.link(o)
            sc = min(1.0, 0.37 / src[1]) if l < 2 else min(1.0, 0.4 / src[1])
            fill.append((o, Vector((x, shelf_y + SHIFT + R.uniform(-0.02, 0.02), z)), sc, 0.5 + 0.05 * (n * 7 % 11), R.uniform(0, 6.28), R))
            n += 1
    for made, home, sc in (
        (rice_sack(), (-1.02, -1.4, G), 1.0), (rice_sack(), (-0.70, -1.12, G), 0.95),
        (sugar_cone(), (-0.45, -0.38, G), 0.95), (sugar_cone(), (-0.58, -0.62, G), 0.9),
        (striped_ball(), (0.95, -0.62, 1.82), 1.0), (striped_ball(), (0.72, -0.60, 1.74), 0.9),
        (geranium(), (0.12, -0.55, G), 1.0), (cooler(), (0.62, 0.65, 4.56), 1.0)):
        fill.append((made[0], Vector(home) + Vector((0, SHIFT, 0)), sc, 0.55 + 0.05 * (n * 5 % 9), R.uniform(0, 6.28), R))
        n += 1
    for x in (0.55, 1.02):  # upturned crates under the eggs and pomegranates
        o = join(wood_crate((0.42, 0.34, 0.17), 2), "stand")
        fill.append((o, Vector((x, -0.48 + SHIFT, G)), 1.0, 0.86, 0.3, R))
    for p in protos:
        bpy.data.objects.remove(p[0], do_unlink=True)
    return items, fill


def fill_pose(entry, t):
    o, home, s, la, a, _ = entry
    la -= 0.14
    u = clamp((t - la) / 1.25)
    e = 1 - (1 - u) ** 1.7
    inside = home.y > SHIFT and home.z < 4
    goal = Vector((math.copysign(2.2 + 1.2 * abs(math.cos(a)), home.x + 0.01), -1.2 + 2.2 * math.sin(a) - (1.2 if inside else 0), 4.4 + 1.2 * math.sin(a * 3)))
    p1 = home + (Vector((0, -2.3, 0.35)) if inside else Vector((0, -0.6, 1.6)))
    p = home * (1 - e) ** 2 + p1 * 2 * e * (1 - e) + goal * e * e
    spin_ = Euler((2.2 * e * math.sin(a), 2.0 * e * math.cos(a * 2), 3.5 * e))
    return p, spin_.to_quaternion(), s * (1 - seg(t, la + 0.45, la + 1.05))


# ---------------------------------------------------------------- cameras

SHOTS = [(1, 106), (107, 154), (155, 202), (203, 480)]


def camera_pose(shot, t):
    """Returns target, azimuth, elevation, distance, lens (mm on a 36 mm wide frame), f-stop, focus point."""
    if shot == 0:
        a = seg(t, 0.0, 2.6)
        b = seg(t, 2.2, 4.2)
        target = Vector((lerp(-0.18, 0.05, a), lerp(-0.35, -0.2, b), lerp(lerp(3.25, 2.95, a), 4.45, b)))
        return target, lerp(lerp(30, 21, a), 9, b), lerp(lerp(14.5, 20, a), 5, b), lerp(lerp(13.2, 13.7, a), 14.6, b), 85, 9.0, None
    if shot == 1:
        u = clamp((t - 4.42) / 2.0)
        return Vector((-0.25, -1.9, lerp(3.05, 2.95, u))), lerp(-46, -30, u), lerp(9, 13, u), lerp(6.4, 5.8, u), 85, 2.8, Vector((-0.4, -2.45, 2.9))
    if shot == 2:
        u = clamp((t - 6.42) / 2.0)
        return Vector((0.35, -0.6, lerp(4.7, 5.0, u))), lerp(30, 16, u), lerp(-27, -24, u), 7.9, 50, 4.0, Vector((0.3, -1.6, 5.0))
    u = seg(t, 8.4, 12.5)
    v = seg(t, 12.0, 21.0)
    return Vector((0, -0.3, lerp(4.72, 4.22, v))), lerp(lerp(-17, 13, u), 8, v), lerp(6, 4.5, v), lerp(lerp(15.0, 14.6, u), 13.2, v), 85, 11.0, None


def build_cameras():
    cams = []
    for i, _ in enumerate(SHOTS):
        c = bpy.data.cameras.new(f"cam{i}")
        c.sensor_fit, c.sensor_width, c.clip_end = "HORIZONTAL", 36, 200
        c.dof.use_dof = True
        c.dof.aperture_blades = 9
        o = bpy.data.objects.new(f"cam{i}", c)
        bpy.context.collection.objects.link(o)
        cams.append(o)
    return cams


def camera_matrix(target, az, el, dist):
    a, e = math.radians(az), math.radians(el)
    d = Vector((math.sin(a) * math.cos(e), -math.cos(a) * math.cos(e), math.sin(e)))
    return Matrix.LocRotScale(target + d * dist, (d).to_track_quat("Z", "Y"), None)


# ---------------------------------------------------------------- light and backdrop


def area(name, at, look, size, power, colour):
    l = bpy.data.lights.new(name, "AREA")
    l.shape, l.size, l.size_y = "RECTANGLE", size[0], size[1]
    l.energy, l.color = power, lin(colour)[:3]
    o = bpy.data.objects.new(name, l)
    bpy.context.collection.objects.link(o)
    o.matrix_world = Matrix.LocRotScale(Vector(at), (Vector(at) - Vector(look)).to_track_quat("Z", "Y"), None)
    return o


def studio():
    m = mat("backdrop", "#EEF1F6", 0.42)
    v, f = [], []
    prof = [(-40, 0), (5, 0)] + [(5 + 5 * math.sin(a), 5 - 5 * math.cos(a)) for a in (math.radians(i * 7.5) for i in range(1, 13))] + [(10, 45)]
    for y, z in prof:
        v += [(-45, y, z), (45, y, z)]
    f = [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(len(prof) - 1)]
    mesh_obj("cyc", v, f, "backdrop", True)
    del m
    w = bpy.data.worlds.new("w")
    w.use_nodes = True
    w.node_tree.nodes["Background"].inputs[0].default_value = lin("#C9D8EE")
    w.node_tree.nodes["Background"].inputs[1].default_value = 0.50
    bpy.context.scene.world = w
    area("key", (-7.5, -8.5, 11), (0, 0, 2.2), (3.6, 3.6), 1950, "#FFF1DF")
    area("fill", (10, -7, 6), (0, 0, 3), (5, 8), 340, "#DCE9FF")
    area("rim", (7, 6.5, 8), (0, 0, 3), (2, 7), 700, "#BBD3FF")
    # Star lattice light, like sun through an old window screen
    l = bpy.data.lights.new("gobo", "SPOT")
    l.energy, l.spot_size, l.spot_blend, l.shadow_soft_size = 5200, math.radians(62), 0.6, 0.10
    l.color = lin("#FFE9CC")[:3]
    l.use_nodes = True
    nt = l.node_tree
    c, s = nt.nodes.new("ShaderNodeTexCoord"), nt.nodes.new("ShaderNodeSeparateXYZ")
    dx, dy = nt.nodes.new("ShaderNodeMath"), nt.nodes.new("ShaderNodeMath")
    dx.operation = dy.operation = "DIVIDE"
    q, i = nt.nodes.new("ShaderNodeCombineXYZ"), nt.nodes.new("ShaderNodeTexImage")
    k = nt.nodes.new("ShaderNodeVectorMath")
    k.operation = "SCALE"
    k.inputs["Scale"].default_value = 6.5
    i.image = bpy.data.images.load(str(TEX / "gobo.png"))
    i.image.colorspace_settings.name = "Non-Color"
    nt.links.new(c.outputs["Normal"], s.inputs[0])
    for out, node in ((0, dx), (1, dy)):
        nt.links.new(s.outputs[out], node.inputs[0])
        nt.links.new(s.outputs[2], node.inputs[1])
    nt.links.new(dx.outputs[0], q.inputs[0])
    nt.links.new(dy.outputs[0], q.inputs[1])
    nt.links.new(q.outputs[0], k.inputs[0])
    nt.links.new(k.outputs[0], i.inputs["Vector"])
    nt.links.new(i.outputs["Color"], nt.nodes["Emission"].inputs["Color"])
    o = bpy.data.objects.new("gobo", l)
    bpy.context.collection.objects.link(o)
    at, look = Vector((-13, -9, 13)), Vector((1.5, 6, 5.0))
    o.matrix_world = Matrix.LocRotScale(at, (at - look).to_track_quat("Z", "Y"), None)
    p = bpy.data.lights.new("shoplight", "AREA")
    p.shape, p.size, p.size_y, p.color = "RECTANGLE", 2.0, 0.5, lin("#FFD9A0")[:3]
    po = bpy.data.objects.new("shoplight", p)
    bpy.context.collection.objects.link(po)
    po.location = (0, SHIFT + 0.45, 2.3)
    e = bpy.data.lights.new("endlight", "AREA")
    e.shape, e.size, e.size_y, e.color = "RECTANGLE", 2.4, 0.2, lin("#FFD9A0")[:3]
    eo = bpy.data.objects.new("endlight", e)
    bpy.context.collection.objects.link(eo)
    at = Vector((0, -0.85, 6.0))
    eo.matrix_world = Matrix.LocRotScale(at, (at - Vector((0, 0.1, 2.6))).to_track_quat("Z", "Y"), None)
    return p, e


# ---------------------------------------------------------------- bake animation


def bake(P, items, fill, cams, shoplight):
    last = {}

    def key(owner, path, value, f):
        v = tuple(value) if hasattr(value, "__len__") else (value,)
        k = (id(owner), path)
        prev = last.get(k)
        if prev and prev[0] == v:
            last[k] = (v, f, False)
            return
        if prev and not prev[2]:  # hold until the frame before the change
            setattr(owner, path, prev[0] if len(prev[0]) > 1 else prev[0][0])
            owner.keyframe_insert(path, frame=prev[1])
        setattr(owner, path, value)
        owner.keyframe_insert(path, frame=f)
        last[k] = (v, f, True)

    quats = {}

    def pose(o, p, q, s, f):
        o.rotation_mode = "QUATERNION"
        if o in quats and quats[o].dot(q) < 0:
            q = -q
        quats[o] = q
        key(o, "location", p, f)
        key(o, "rotation_quaternion", q, f)
        key(o, "scale", s if hasattr(s, "__len__") else (s, s, s), f)

    rad = math.radians
    gobo = bpy.data.objects["gobo"]
    gobo.rotation_mode = "QUATERNION"
    gobo_rest = gobo.matrix_basis.to_quaternion()
    for f in range(0, LAST + 2):
        t = max(0, f - 1) / FPS
        m = phone_matrix(t)
        loc, q, _ = m.decompose()
        pose(P["phone"], loc, q, 1, f)
        flat = seg(t, 1.0, 1.42)
        key(P["awning"], "rotation_euler", (rad(66) * flat, 0, 0), f)
        key(P["features"], "scale", (1, lerp(1, 0.22, flat), 1), f)
        key(P["awning"], "scale", (1, 1, 1), f)
        key(P["facade"], "rotation_euler", (rad(90) * seg(t, 1.22, 1.88, "drop"), 0, 0), f)
        key(P["ground"], "location", (0, 0, -0.42 * seg(t, 1.15, 1.7)), f)
        key(P["counter"], "scale", (1, 1, max(0.001, 1 - seg(t, 1.1, 1.5))), f)
        key(P["counter"], "location", (0, 0, 0.0), f)
        key(P["lamps"], "location", (0, 0.0, 2.3 + 1.2 * seg(t, 0.9, 1.4)), f)
        gone = 1 - seg(t, 1.0, 1.4)
        key(P["lamps"], "scale", (max(gone, 0.001),) * 3, f)
        key(P["tree"], "scale", (max(1 - seg(t, 0.95, 1.4, "in"), 0.001),) * 3, f)
        for s in (-1, 1):
            key(P[f"side{s}"], "rotation_euler", (0, 0, -s * rad(90) * seg(t, 1.74 + 0.04 * (s + 1), 2.24 + 0.04 * (s + 1), "io")), f)
        # The roof slab hangs forward (-90) while the shop stands, then opens in line with the wall
        key(P["roof"], "rotation_euler", (rad(90) * (1 - seg(t, 1.72, 2.3)), 0, 0), f)
        key(P["back"], "rotation_euler", (rad(90) * seg(t, 2.06, 2.78, "drop"), 0, 0), f)
        op = seg(t, 15.9, 16.7, "back")
        key(P["awning2pivot"], "scale", (1, max(op, 0.001), max(op, 0.001)), f)
        hide = t < 15.85
        for o in P["awning2pivot"].children:
            key(o, "hide_render", hide, f)
            key(o, "hide_viewport", hide, f)
        turn = Quaternion((0, 0, 1), rad(-2.5 + 0.25 * t)) @ gobo_rest
        key(gobo, "rotation_quaternion", turn, f)
        key(shoplight[0], "energy", 330 * (1 - seg(t, 0.9, 1.5)), f)
        key(shoplight[1], "energy", 60 * seg(t, 16.2, 17.0), f)
        glow = 0.25 + 1.1 * math.exp(-((t - 2.76) / 0.25) ** 2) + 0.9 * seg(t, 15.9, 16.6)
        for a in (10.75, 11.75, 12.75):
            glow += 0.7 * math.exp(-((t - a - 0.05) / 0.16) ** 2)
        key(MATS["glow"].node_tree.nodes["Principled BSDF"].inputs["Emission Strength"], "default_value", glow * 2.2, f)
        for it in items:
            p, q, s = it.pose(t, min(f, LAST))
            pose(it.obj, p, q, s, f)
        for e in fill:
            p, q, s = fill_pose(e, t)
            if s < 0.002:
                key(e[0], "hide_render", True, f)
                key(e[0], "hide_viewport", True, f)
                continue
            if f == 0:
                key(e[0], "hide_render", False, f)
                key(e[0], "hide_viewport", False, f)
            pose(e[0], p, q, s, f)
        for i, (a, b) in enumerate(SHOTS):
            if a - 1 <= f <= b + 1:
                target, az, el, dist, lens, stop, focus = camera_pose(i, t)
                cm = camera_matrix(target, az, el, dist)
                loc, q, _ = cm.decompose()
                pose(cams[i], loc, q, 1, f)
                cams[i].data.lens = lens
                cams[i].data.dof.aperture_fstop = stop
                key(cams[i].data.dof, "focus_distance", ((focus or target - Vector((0, 0.6, 0))) - loc).length, f)
    for act in bpy.data.actions:
        for layer in act.layers:
            for strip in layer.strips:
                for bag in strip.channelbags:
                    for fc in bag.fcurves:
                        for kp in fc.keyframe_points:
                            kp.interpolation = "CONSTANT" if "hide" in fc.data_path else "LINEAR"


def setup_render(a):
    s = bpy.context.scene
    s.render.resolution_x, s.render.resolution_y = a.width, a.width * 16 // 9
    s.render.fps, s.frame_start, s.frame_end = FPS, 1, LAST
    s.render.image_settings.file_format = "PNG"
    if a.fast:
        s.render.engine = "BLENDER_WORKBENCH"
        s.display.shading.light = "STUDIO"
        s.display.shading.color_type = "MATERIAL"
        s.display.shading.show_cavity = True
        s.display.render_aa = "FXAA"
        s.view_settings.view_transform = "Standard"
        return
    s.render.engine = "CYCLES"
    c = s.cycles
    c.device, c.samples, c.use_adaptive_sampling, c.adaptive_threshold = "CPU", a.samples, True, 0.15
    c.adaptive_min_samples = 4
    c.use_denoising, c.denoiser, c.denoising_input_passes = True, "OPENIMAGEDENOISE", "RGB_ALBEDO_NORMAL"
    c.denoising_prefilter, c.denoising_quality = "FAST", "BALANCED"
    c.max_bounces, c.diffuse_bounces, c.glossy_bounces, c.transmission_bounces, c.transparent_max_bounces = 4, 2, 3, 2, 6
    c.caustics_reflective = c.caustics_refractive = False
    c.sample_clamp_indirect, c.sample_clamp_direct = 3.0, 12.0
    c.blur_glossy = 1.0
    c.use_light_tree = False  # a third faster here, same picture
    c.seed = 1
    s.render.use_persistent_data = True
    s.render.use_motion_blur = not a.still
    s.render.motion_blur_shutter = 0.45
    s.view_settings.view_transform = "AgX"
    s.view_settings.look = "AgX - Medium High Contrast"
    s.view_settings.exposure = a.exposure


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--out", default=str(HERE.parent / "work/frames"))
    p.add_argument("--width", type=int, default=900)
    p.add_argument("--samples", type=int, default=8)
    p.add_argument("--frames", default=f"1-{LAST}", help="ranges such as 1-106,200,300-310")
    p.add_argument("--step", type=int, default=1)
    p.add_argument("--exposure", type=float, default=0.3)
    p.add_argument("--fast", action="store_true")
    p.add_argument("--still", action="store_true", help="no motion blur")
    p.add_argument("--save")
    a = p.parse_args(sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else [])
    began = time.time()
    bpy.ops.wm.read_factory_settings(use_empty=True)
    setup_render(a)
    materials()
    light = studio()
    parts = build_shop()
    items, fill = build_items()
    cams = build_cameras()
    bake(parts, items, fill, cams, light)
    print(f"built in {time.time() - began:.1f}s", flush=True)
    if a.save:
        bpy.ops.wm.save_as_mainfile(filepath=str(Path(a.save).resolve()))
    out = Path(a.out).resolve()
    out.mkdir(parents=True, exist_ok=True)
    scene = bpy.context.scene
    for part in a.frames.split(","):
        lo, _, hi = part.partition("-")
        for f in range(int(lo), int(hi or lo) + 1, a.step):
            path = out / f"{f:04d}.png"
            if path.exists():
                continue
            began = time.time()
            scene.frame_set(f)
            scene.camera = cams[next(i for i, (x, y) in enumerate(SHOTS) if x <= f <= y)]
            tmp = out / f"tmp-{f:04d}.png"
            scene.render.filepath = str(tmp)
            bpy.ops.render.render(write_still=True)
            tmp.rename(path)
            print(f"frame {f} {time.time() - began:.1f}s", flush=True)


main()
