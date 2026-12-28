#!/usr/bin/env python3
"""Generate standalone editable HTML slides and SVG illustrations from design-spec.json."""
from pathlib import Path
import base64, html, json, os, re

HERE = Path(__file__).resolve().parent
SPEC = json.loads((HERE / "design-spec.json").read_text(encoding="utf-8"))

def font_dir():
    candidates = []
    if os.environ.get("QTARAZ_FONT_DIR"):
        candidates.append(Path(os.environ["QTARAZ_FONT_DIR"]))
    candidates += [HERE / "fonts"] + [parent / "fonts" for parent in HERE.parents] + [Path("/workspace/qtaraz-media-lab/fonts")]
    for p in candidates:
        if (p / "Vazirmatn-Regular.ttf").exists():
            return p
    raise SystemExit("Vazirmatn fonts not found. Set QTARAZ_FONT_DIR.")

def fonts():
    # Reuse embedded fonts when the project has been moved without a separate font folder.
    try:
        d = font_dir()
    except SystemExit:
        existing = HERE / "slide-01.html"
        if existing.exists():
            found = re.findall(r"@font-face\{.*?\}", existing.read_text(encoding="utf-8"))
            if len(found) == 4:
                return chr(10).join(found)
        raise
    out = []
    for name, weight in [("Regular", 400), ("Medium", 500), ("Bold", 700), ("ExtraBold", 800)]:
        b = base64.b64encode((d / f"Vazirmatn-{name}.ttf").read_bytes()).decode()
        out.append(f"@font-face{{font-family:'Vazirmatn';src:url(data:font/ttf;base64,{b}) format('truetype');font-weight:{weight};font-style:normal;}}")
    return "\n".join(out)

N = "#0F1E3A"
D = "#0B1528"
W = "#FFFFFF"
O = "#F8FAFC"
B = "#2563EB"
L = "#DBE5F5"
M = "#B8C7DE"

def line(x1, y1, x2, y2, color=L, width=10):
    return f'<path d="M{x1} {y1}H{x2}" stroke="{color}" stroke-width="{width}" stroke-linecap="round"/>' if y1 == y2 else f'<path d="M{x1} {y1}L{x2} {y2}" stroke="{color}" stroke-width="{width}" stroke-linecap="round"/>'

def dots(x, y, cols, rows, gap, color, r=2.5):
    return "".join(f'<circle cx="{x+i*gap}" cy="{y+j*gap}" r="{r}" fill="{color}"/>' for i in range(cols) for j in range(rows))

def plus(x, y, s, color, sw=4):
    return f'<path d="M{x-s} {y}H{x+s}M{x} {y-s}V{y+s}" stroke="{color}" stroke-width="{sw}" stroke-linecap="round"/>'

def q(x, y, size, color):
    return f'<text x="{x}" y="{y}" text-anchor="middle" dominant-baseline="central" font-family="Vazirmatn" font-weight="800" font-size="{size}" fill="{color}">؟</text>'

def num(x, y, size, color, value):
    return f'<text x="{x}" y="{y}" text-anchor="middle" dominant-baseline="central" font-family="Vazirmatn" font-weight="700" font-size="{size}" fill="{color}">{value}</text>'

def svg(name, w, h, content):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none" role="img" aria-label="{name}">{content}</svg>'

def checklist():
    # Neighborhood storefront behind a paper checklist. All items remain open questions.
    c = []
    c.append(f'<path d="M196 552V276C196 126 318 12 468 12S740 126 740 276V552Z" fill="{N}"/>')
    c.append(f'<path d="M166 552V276C166 109 301 -18 468 -18" stroke="#294066" stroke-width="0"/>')
    c.append(f'<path d="M170 552V278C170 113 303 0 468 0" />')
    # remove empty paths later
    c = c[:1]
    c.append(f'<path d="M168 552V278C168 125 302 0 468 0" stroke="#294066" stroke-width="0"/>')
    c.pop()
    c.append(f'<circle cx="468" cy="292" r="260" stroke="#294066" stroke-width="2"/>')
    c.append(f'<circle cx="468" cy="292" r="286" stroke="#1B2D4C" stroke-width="2" stroke-dasharray="3 12"/>')
    c.append(dots(48, 90, 5, 5, 20, "#34496D"))
    c.append(dots(808, 390, 5, 5, 20, "#34496D"))

    # Storefront on the right
    c.append('<g id="neighborhood-store">')
    c.append(f'<rect x="548" y="112" width="310" height="414" rx="8" fill="#E8EEF8"/>')
    c.append(f'<rect x="532" y="92" width="342" height="62" rx="8" fill="#C9D7ED"/>')
    c.append(f'<rect x="620" y="110" width="166" height="24" rx="4" fill="{N}"/>')
    # windows
    c.append(f'<rect x="572" y="260" width="150" height="220" rx="4" fill="{N}"/>')
    c.append(f'<path d="M744 480V312a42 42 0 0 1 84 0V480Z" fill="{B}"/>')
    c.append(f'<path d="M758 480V314a28 28 0 0 1 56 0V480Z" fill="#1D4ED8"/>')
    c.append(f'<circle cx="770" cy="398" r="5" fill="{O}"/>')
    # shelves and generic goods
    for sy in (326, 398, 468):
        c.append(f'<path d="M580 {sy}H714" stroke="#7890B5" stroke-width="6"/>')
    goods = [
        (586, 292, 28, 34, "#F8FAFC"), (622, 282, 34, 44, "#93B4F5"), (666, 298, 38, 28, "#E8EEF8"),
        (588, 360, 38, 38, "#93B4F5"), (636, 350, 26, 48, "#F8FAFC"), (672, 366, 32, 32, "#C9D7ED"),
        (588, 430, 30, 38, "#F8FAFC"), (628, 422, 36, 46, "#C9D7ED"), (674, 434, 30, 34, "#93B4F5")
    ]
    for x,y,w,h,col in goods:
        c.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="{col}"/>')
    # awning
    c.append(f'<path d="M548 154H858L888 222H518Z" fill="{O}"/>')
    for i in range(6):
        top1 = 548 + i * 310/6
        top2 = 548 + (i+1) * 310/6
        bot1 = 518 + i * 370/6
        bot2 = 518 + (i+1) * 370/6
        col = B if i % 2 == 0 else O
        c.append(f'<path d="M{top1:.2f} 154H{top2:.2f}L{bot2:.2f} 222V230Q{(bot1+bot2)/2:.2f} 258 {bot1:.2f} 230V222Z" fill="{col}"/>')
    c.append(f'<rect x="532" y="480" width="342" height="46" fill="#C9D7ED"/>')
    c.append('</g>')

    # left paper stack
    c.append('<g id="back-papers" transform="rotate(-13 300 310)">')
    c.append(f'<rect x="116" y="142" width="300" height="360" rx="16" fill="#294066"/>')
    c.append(f'<rect x="132" y="126" width="300" height="360" rx="16" fill="#3A527A"/>')
    c.append('</g>')

    # clipboard
    c.append('<g id="readiness-checklist" transform="rotate(-5 420 290)">')
    c.append(f'<rect x="230" y="78" width="410" height="466" rx="26" fill="#050D1B" opacity=".45"/>')
    c.append(f'<rect x="216" y="62" width="410" height="466" rx="26" fill="{B}"/>')
    c.append(f'<rect x="240" y="94" width="362" height="410" rx="12" fill="{O}"/>')
    c.append(f'<rect x="350" y="40" width="142" height="76" rx="18" fill="{D}" stroke="#8DA4C8" stroke-width="3"/>')
    c.append(f'<rect x="382" y="28" width="78" height="42" rx="16" fill="#C9D7ED"/>')
    c.append(f'<circle cx="421" cy="49" r="8" fill="{N}"/>')
    c.append(line(454, 148, 566, 148, N, 16))
    c.append(line(510, 176, 566, 176, M, 10))
    for i, yy in enumerate((236, 326, 416)):
        c.append(f'<rect x="270" y="{yy-36}" width="302" height="76" rx="12" fill="#EDF2FA"/>')
        c.append(f'<rect x="506" y="{yy-20}" width="44" height="44" rx="10" fill="{W}" stroke="{B}" stroke-width="3.5"/>')
        c.append(num(528, yy+3, 27, B, ["۱","۲","۳"][i]))
        c.append(line(354, yy-7, 480, yy-7, N, 11))
        c.append(line(400, yy+14, 480, yy+14, M, 9))
        c.append(q(310, yy+1, 44, B))
    c.append('</g>')

    # question bubble
    c.append('<g id="question-bubble">')
    c.append(f'<path d="M104 302H222a24 24 0 0 1 24 24V394a24 24 0 0 1-24 24H174l-34 30v-30H104a24 24 0 0 1-24-24V326a24 24 0 0 1 24-24Z" fill="{O}"/>')
    c.append(q(163, 360, 82, B))
    c.append('</g>')
    c.append(plus(112, 500, 14, "#93B4F5"))
    c.append(plus(840, 72, 13, "#93B4F5"))
    c.append(f'<path d="M72 548H864" stroke="#34496D" stroke-width="2"/>')
    return svg("تصویرسازی چک‌لیست آمادگی فروشگاه", 936, 560, "".join(c))

def sources():
    c = []
    c.append(f'<rect width="936" height="650" rx="28" fill="{N}"/>')
    c.append('<defs><clipPath id="srcclip"><rect width="936" height="650" rx="28"/></clipPath></defs>')
    c.append('<g clip-path="url(#srcclip)">')
    c.append(f'<path d="M208 650V310C208 166 324 50 468 50S728 166 728 310V650Z" fill="#172B4D"/>')
    c.append(f'<path d="M174 650V310C174 148 306 16 468 16S762 148 762 310V650" stroke="#30476D" stroke-width="2"/>')
    c.append(f'<path d="M140 650V310C140 129 287 -18 468 -18S796 129 796 310V650" stroke="#22385C" stroke-width="2"/>')
    c.append(dots(48, 48, 5, 4, 20, "#3B5075"))
    c.append(dots(808, 520, 5, 4, 20, "#3B5075"))

    # back document
    c.append('<g id="reference-pages" transform="rotate(10 510 270)">')
    c.append(f'<rect x="322" y="84" width="340" height="424" rx="14" fill="#081120" opacity=".35"/>')
    c.append(f'<rect x="310" y="70" width="340" height="424" rx="14" fill="{B}"/>')
    c.append('</g>')
    c.append('<g id="reference-document" transform="rotate(-7 440 270)">')
    c.append(f'<path d="M270 66H510L584 140V500a14 14 0 0 1-14 14H270a14 14 0 0 1-14-14V80a14 14 0 0 1 14-14Z" fill="{O}"/>')
    c.append(f'<path d="M510 66V126a14 14 0 0 0 14 14H584Z" fill="#C9D7ED"/>')
    c.append(f'<rect x="292" y="112" width="64" height="64" rx="14" fill="#E8EEF8"/>')
    c.append(q(324, 144, 44, B))
    c.append(line(382, 130, 488, 130, N, 14))
    c.append(line(414, 158, 488, 158, M, 10))
    for i, yy in enumerate((220, 282, 344, 406)):
        c.append(f'<circle cx="540" cy="{yy}" r="7" fill="{B if i == 0 else M}"/>')
        c.append(line(300 + (i%2)*30, yy, 512, yy, "#C9D7ED", 12))
        c.append(line(374, yy+24, 512, yy+24, "#E8EEF8", 10))
    c.append('</g>')

    # open book in foreground
    c.append('<g id="open-book">')
    c.append(f'<ellipse cx="438" cy="590" rx="310" ry="22" fill="#081120" opacity=".5"/>')
    c.append(f'<path d="M126 390Q284 354 438 414Q592 354 750 390V566Q590 538 438 590Q286 538 126 566Z" fill="{B}"/>')
    c.append(f'<path d="M144 370Q292 340 438 398Q584 340 732 370V548Q582 520 438 570Q294 520 144 548Z" fill="#C9D7ED"/>')
    c.append(f'<path d="M154 350Q300 322 438 382V550Q300 496 154 530Z" fill="{O}"/>')
    c.append(f'<path d="M722 350Q576 322 438 382V550Q576 496 722 530Z" fill="{W}"/>')
    c.append(f'<path d="M438 382V550" stroke="#9FB1CD" stroke-width="4"/>')
    for i in range(4):
        yy = 394 + i*30
        c.append(f'<path d="M194 {yy-8}Q300 {yy-16} 398 {yy+18}" stroke="{N if i==0 else L}" stroke-width="{12 if i==0 else 10}" stroke-linecap="round"/>')
        c.append(f'<path d="M478 {yy+18}Q576 {yy-16} 682 {yy-8}" stroke="{N if i==0 else L}" stroke-width="{12 if i==0 else 10}" stroke-linecap="round"/>')
    c.append(f'<path d="M626 350V444L646 428L666 444V352Z" fill="{B}"/>')
    c.append('</g>')

    # magnifying glass
    c.append('<g id="review-lens">')
    c.append(f'<path d="M758 300L846 394" stroke="#081120" stroke-width="48" stroke-linecap="round" opacity=".35" transform="translate(8 12)"/>')
    c.append(f'<path d="M754 294L840 386" stroke="{O}" stroke-width="36" stroke-linecap="round"/>')
    c.append(f'<path d="M782 324L840 386" stroke="{B}" stroke-width="36" stroke-linecap="round"/>')
    c.append(f'<circle cx="694" cy="230" r="104" fill="#DCE8FF" fill-opacity=".94" stroke="{O}" stroke-width="18"/>')
    c.append(f'<circle cx="694" cy="230" r="116" stroke="{B}" stroke-width="5"/>')
    c.append(q(694, 232, 112, N))
    c.append(f'<path d="M626 190A78 78 0 0 1 666 158" stroke="{W}" stroke-width="10" stroke-linecap="round"/>')
    c.append('</g>')
    c.append(plus(112, 238, 15, "#93B4F5"))
    c.append('</g>')
    return svg("تصویرسازی بررسی منابع و پرسش‌ها", 936, 650, "".join(c))

def equipment():
    c = []
    c.append(f'<rect width="936" height="650" rx="28" fill="#E8EEF8"/>')
    c.append('<defs><clipPath id="eqclip"><rect width="936" height="650" rx="28"/></clipPath></defs>')
    c.append('<g clip-path="url(#eqclip)">')
    c.append(f'<circle cx="480" cy="310" r="270" fill="#F8FAFC"/>')
    c.append(f'<circle cx="480" cy="310" r="306" stroke="#CDD9EC" stroke-width="2"/>')
    c.append(f'<circle cx="480" cy="310" r="342" stroke="#D5E0F0" stroke-width="2" stroke-dasharray="3 12"/>')
    c.append(dots(44, 44, 5, 4, 20, "#A9BBD6"))
    c.append(dots(812, 44, 5, 4, 20, "#A9BBD6"))

    # counter
    c.append(f'<path d="M0 450H936V650H0Z" fill="#D5E0F0"/>')
    c.append(f'<path d="M0 450H936" stroke="#B8C7DE" stroke-width="3"/>')
    c.append(f'<path d="M0 574H936V650H0Z" fill="{N}"/>')

    # generic laptop / software, abstract code symbol only
    c.append('<g id="generic-computer" transform="translate(0 40)">')
    c.append(f'<ellipse cx="470" cy="424" rx="250" ry="18" fill="#B8C7DE"/>')
    c.append(f'<rect x="260" y="92" width="420" height="296" rx="20" fill="{N}"/>')
    c.append(f'<rect x="278" y="110" width="384" height="258" rx="8" fill="{D}"/>')
    c.append(f'<circle cx="470" cy="101" r="3" fill="#7890B5"/>')
    c.append(f'<path d="M400 184L344 238L400 292" stroke="{O}" stroke-width="18" stroke-linecap="round" stroke-linejoin="round"/>')
    c.append(f'<path d="M596 184L650 238L596 292" stroke="{O}" stroke-width="18" stroke-linecap="round" stroke-linejoin="round"/>')
    c.append(f'<path d="M490 170L450 306" stroke="#60A5FA" stroke-width="18" stroke-linecap="round"/>')
    c.append(f'<path d="M260 388H680L724 424H216Z" fill="#FFFFFF" stroke="#9FB1CD" stroke-width="3" stroke-linejoin="round"/>')
    c.append(f'<path d="M426 390H514L526 404H414Z" fill="#C9D7ED"/>')
    c.append('</g>')

    # generic receipt printer on right
    c.append('<g id="generic-printer" transform="translate(65 116) scale(.92)">')
    c.append(f'<ellipse cx="770" cy="464" rx="132" ry="16" fill="#A9BBD6"/>')
    c.append(f'<path d="M700 352V236L718 248L736 236L754 248L772 236L790 248L808 236L826 248V352Z" fill="{W}" stroke="#9FB1CD" stroke-width="3" stroke-linejoin="round"/>')
    c.append(line(728, 278, 800, 278, N, 9))
    c.append(line(744, 302, 800, 302, M, 9))
    c.append(line(728, 326, 800, 326, M, 9))
    c.append(f'<path d="M654 352Q654 334 674 334H854Q874 334 880 354L894 438Q894 462 870 462H658Q636 462 638 438Z" fill="{B}"/>')
    c.append(f'<path d="M638 424H892L894 438Q894 462 870 462H658Q636 462 638 438Z" fill="#1D4ED8"/>')
    c.append(f'<rect x="682" y="348" width="164" height="16" rx="8" fill="{D}"/>')
    c.append(f'<circle cx="852" cy="396" r="7" fill="{W}"/>')
    c.append(line(670, 396, 724, 396, "#93B4F5", 8))
    c.append('</g>')

    # barcode scanner on left
    c.append('<g id="generic-scanner" transform="translate(-9 112) scale(.90) rotate(-12 190 300)">')
    c.append(f'<path d="M164 300H238L222 446Q220 466 198 466H158Q138 464 144 442Z" fill="{N}"/>')
    c.append(f'<path d="M226 310H270Q272 344 232 354" fill="{N}"/>')
    c.append(f'<path d="M92 222H276Q310 222 318 252L326 292Q326 316 300 320H112Q76 320 70 292L66 254Q66 226 92 222Z" fill="{N}"/>')
    c.append(f'<path d="M270 222H302Q322 224 328 248L338 296Q338 318 314 320H276Z" fill="{B}"/>')
    c.append(f'<path d="M316 244L328 244L336 298L322 298Z" fill="{D}"/>')
    c.append(f'<path d="M100 246H246" stroke="#52698F" stroke-width="9" stroke-linecap="round"/>')
    c.append(f'<path d="M148 438H222L220 456Q218 468 200 468H158Q140 466 144 450Z" fill="{B}"/>')
    c.append('</g>')

    # small question tile
    c.append('<g id="compatibility-question">')
    c.append(f'<circle cx="710" cy="132" r="54" fill="{B}" stroke="#E8EEF8" stroke-width="10"/>')
    c.append(q(710, 133, 66, W))
    c.append('</g>')
    c.append('</g>')
    return svg("تصویرسازی تجهیزات عمومی فروشگاه و نرم‌افزار", 936, 650, "".join(c))

def receipt():
    c = []
    c.append(f'<circle cx="468" cy="238" r="226" fill="{N}"/>')
    c.append(f'<circle cx="468" cy="238" r="252" stroke="#22385C" stroke-width="2"/>')
    c.append(dots(42, 64, 5, 5, 20, "#34496D"))
    c.append(dots(814, 330, 5, 5, 20, "#34496D"))

    # connecting abstract paths, not a transaction status
    c.append(f'<path d="M170 250H310M626 250H766" stroke="#52698F" stroke-width="3" stroke-dasharray="8 10"/>')

    # left notebook
    c.append('<g id="record-notebook" transform="rotate(-10 174 250)">')
    c.append(f'<rect x="92" y="142" width="164" height="220" rx="16" fill="#294066"/>')
    c.append(f'<rect x="82" y="130" width="164" height="220" rx="16" fill="#C9D7ED"/>')
    c.append(f'<path d="M112 130V350" stroke="#8DA4C8" stroke-width="4"/>')
    for yy in (184, 224, 264, 304):
        c.append(line(136, yy, 218 if yy != 304 else 190, yy, N, 9))
    c.append('</g>')

    # back receipt
    c.append('<g transform="rotate(12 500 240)">')
    c.append(f'<path d="M354 46H622V438L600 424L578 438L556 424L534 438L512 424L490 438L468 424L446 438L424 424L402 438L380 424L354 438Z" fill="{B}"/>')
    c.append('</g>')

    # main abstract receipt
    c.append('<g id="abstract-receipt" transform="rotate(-4 464 238)">')
    c.append(f'<path d="M330 24H598V450L576 434L554 450L532 434L510 450L488 434L466 450L444 434L422 450L400 434L378 450L356 434L330 450Z" fill="{O}"/>')
    c.append(f'<rect x="426" y="62" width="76" height="76" rx="18" fill="#E8EEF8"/>')
    c.append(f'<path d="M448 84H480M448 100H480M448 116H468" stroke="{B}" stroke-width="7" stroke-linecap="round"/>')
    c.append(line(398, 166, 530, 166, N, 14))
    c.append(f'<path d="M362 202H566" stroke="#B8C7DE" stroke-width="3" stroke-dasharray="8 8"/>')
    for i, yy in enumerate((238, 280, 322)):
        c.append(f'<circle cx="558" cy="{yy}" r="7" fill="{B}"/>')
        c.append(line(420 + (i%2)*24, yy, 534, yy, "#9FB1CD", 11))
        c.append(line(366, yy, 390, yy, L, 11))
    c.append(f'<path d="M362 358H566" stroke="#B8C7DE" stroke-width="3" stroke-dasharray="8 8"/>')
    c.append(line(442, 394, 566, 394, N, 13))
    c.append('</g>')

    # magnifier
    c.append('<g id="follow-up-lens">')
    c.append(f'<path d="M716 294L790 376" stroke="#081120" stroke-width="42" stroke-linecap="round" opacity=".5" transform="translate(6 10)"/>')
    c.append(f'<path d="M710 288L784 370" stroke="{B}" stroke-width="34" stroke-linecap="round"/>')
    c.append(f'<circle cx="650" cy="222" r="88" fill="{N}" stroke="{O}" stroke-width="14"/>')
    c.append(q(650, 224, 100, W))
    c.append('</g>')

    # right speech bubble
    c.append('<g id="follow-up-question">')
    c.append(f'<path d="M770 76H858a18 18 0 0 1 18 18V154a18 18 0 0 1-18 18H806l-28 24v-24H770a18 18 0 0 1-18-18V94a18 18 0 0 1 18-18Z" fill="#C9D7ED"/>')
    for xx in (788, 814, 840):
        c.append(f'<circle cx="{xx}" cy="124" r="6" fill="{N}"/>')
    c.append('</g>')
    c.append(plus(112, 424, 13, "#93B4F5"))
    return svg("تصویرسازی انتزاعی رسید و پیگیری پرسش‌ها", 936, 480, "".join(c))

CSS = """
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1080px;height:1350px;overflow:hidden}
body{font-family:'Vazirmatn',sans-serif;letter-spacing:0;-webkit-font-smoothing:antialiased;text-rendering:geometricPrecision}
.slide{position:relative;width:1080px;height:1350px;overflow:hidden;direction:rtl;text-align:right;background:#F8FAFC;color:#0F1E3A}
.dark{background:#0B1528;color:#F8FAFC}
header{position:absolute;top:52px;right:72px;left:72px;height:76px;display:flex;align-items:center;justify-content:space-between;border-bottom:2px solid #D8E1EE;padding-bottom:18px}
.dark header{border-color:#2A3B59}
.series{display:flex;align-items:center;gap:14px;font-size:25px;font-weight:500}
.series:before{content:"";display:block;width:12px;height:12px;background:#2563EB;border-radius:2px}
.dark .series:before{background:#60A5FA}
.brand{font-family:'Vazirmatn',sans-serif;font-size:30px;font-weight:800;direction:ltr;unicode-bidi:isolate}
.label{position:absolute;top:164px;right:72px;display:flex;align-items:center;gap:14px;font-size:28px;font-weight:700;color:#2563EB;line-height:1.5}
.dark .label{color:#BFDBFE}
.label .tag{display:inline-flex;align-items:center;justify-content:center;min-width:48px;height:44px;padding:0 12px;border-radius:8px;background:#2563EB;color:white;font-size:25px}
h1{position:absolute;right:72px;left:72px;font-weight:800;letter-spacing:0;line-height:1.38;margin:0}
h1 .ln{display:block;white-space:nowrap}
.art{position:absolute;right:72px;left:72px}
.art svg{display:block;width:100%;height:auto}
.body{position:absolute;right:72px;left:72px;font-weight:700;line-height:1.5}
.body .ln{display:block;white-space:nowrap}
footer{position:absolute;left:72px;right:72px;bottom:44px;height:76px;border-top:2px solid #D8E1EE;display:flex;align-items:center;justify-content:space-between;padding-top:20px}
.dark footer{border-color:#2A3B59}
.progress{display:flex;align-items:center;gap:18px}
.segments{display:flex;gap:8px;direction:rtl}
.segments i{display:block;width:42px;height:7px;border-radius:8px;background:#D8E1EE}
.segments i.active{background:#2563EB;width:76px}
.dark .segments i{background:#344562}
.dark .segments i.active{background:#60A5FA}
.counter{font-size:25px;font-weight:700;direction:ltr;unicode-bidi:isolate;font-variant-numeric:tabular-nums}
.note{display:flex;align-items:center;gap:12px;font-size:24px;font-weight:500;color:#3F4D63}
.dark .note{color:#CBD5E1}
.note svg{width:30px;height:30px}

/* Slide 1 */
#slide-01 .label{top:158px}
#slide-01 h1{top:216px;font-size:91px;line-height:1.43}
#slide-01 h1 .highlight{color:#FFFFFF}
#slide-01 h1 .highlight span{display:inline-block;background:#2563EB;padding:0 20px 4px;border-radius:10px;line-height:1.32}
#slide-01 .art{top:650px}

/* Slide 2 */
#slide-02 h1{top:224px;font-size:100px;line-height:1.4}
#slide-02 .art{top:382px}
#slide-02 .art svg{height:650px}
#slide-02 .body{top:1060px;height:140px;display:flex;align-items:center;gap:24px;font-size:43px}
#slide-02 .body:before{content:"";flex:none;width:10px;height:76px;background:#2563EB;border-radius:8px}

/* Slide 3 */
#slide-03 h1{top:224px;font-size:75px;line-height:1.86}
#slide-03 .art{top:382px}
#slide-03 .body{top:1060px;height:140px;display:flex;align-items:center;gap:24px;font-size:42px;line-height:1.5}
#slide-03 .body:before{content:"";flex:none;width:10px;height:76px;background:#2563EB;border-radius:8px}

/* Slide 4 */
#slide-04 h1{top:216px;font-size:91px;line-height:1.38}
#slide-04 .art{top:482px}
#slide-04 .body{top:1000px;height:204px;background:#2563EB;color:#FFFFFF;border-radius:24px;padding:30px 40px;display:flex;flex-direction:column;justify-content:center;gap:12px}
#slide-04 .body .cta-kicker{display:flex;align-items:center;gap:12px;font-size:25px;font-weight:500;line-height:1.3;color:#FFFFFF}
#slide-04 .body .cta-kicker svg{width:32px;height:32px}
#slide-04 .body .cta{font-size:46px;font-weight:800;line-height:1.5}
"""

def esc(s):
    return html.escape(s, quote=True)

def build():
    illustrations = {
        "checklist": checklist(),
        "sources": sources(),
        "equipment": equipment(),
        "receipt": receipt(),
    }
    fontcss = fonts()
    illdir = HERE / "illustrations"
    illdir.mkdir(exist_ok=True)
    for name, content in illustrations.items():
        standalone = content.replace('role="img"', 'role="img"', 1)
        idx = standalone.index(">") + 1
        standalone = standalone[:idx] + "<style>" + fontcss + "</style>" + standalone[idx:]
        (illdir / f"{name}.svg").write_text(standalone, encoding="utf-8")

    for i, s in enumerate(SPEC["slides"]):
        lines = []
        for j, t in enumerate(s["headline"]):
            if s.get("highlightLine") == j:
                lines.append(f'<span class="ln highlight"><span>{esc(t)}</span></span>')
            else:
                lines.append(f'<span class="ln">{esc(t)}</span>')
        body = ""
        if s["body"]:
            if i == 3:
                body = '<div class="body"><div class="cta-kicker"><svg viewBox="0 0 32 32" fill="none" aria-hidden="true"><path d="M5 6h22a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H14l-7 5v-5H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2Z" stroke="currentColor" stroke-width="2.5" stroke-linejoin="round"/></svg><span>پرسش شما</span></div><div class="cta">' + "".join(f'<span class="ln">{esc(t)}</span>' for t in s["body"]) + '</div></div>'
            else:
                body = '<div class="body"><div>' + "".join(f'<span class="ln">{esc(t)}</span>' for t in s["body"]) + '</div></div>'
        segments = "".join(f'<i class="{"active" if k == i else ""}"></i>' for k in range(4))
        arrow = '<svg viewBox="0 0 32 32" fill="none" aria-hidden="true"><path d="M26 16H6M14 7l-9 9 9 9" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg>' if i < 3 else ""
        tag = f'<span class="tag">{["۱","۲","۳"][i-1]}</span>' if i else ""
        doc = f"""<!DOCTYPE html>
<html lang="fa" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=1080, initial-scale=1">
<title>{esc(SPEC["title"])} — {s["indicator"]}</title>
<style>
{fontcss}
{CSS}
</style>
</head>
<body>
<main class="slide {s["theme"]}" id="{s["id"]}">
<header><div class="series">{esc(SPEC["title"])}</div><div class="brand">{esc(SPEC["brandText"])}</div></header>
<div class="label">{tag}<span>{esc(s["label"])}</span></div>
<h1>{"".join(lines)}</h1>
<div class="art">{illustrations[s["illustration"]]}</div>
{body}
<footer><div class="progress"><span class="counter" dir="ltr">{s["indicator"]}</span><div class="segments" aria-hidden="true">{segments}</div></div><div class="note"><span>{esc(s["footerNote"])}</span>{arrow}</div></footer>
</main>
</body>
</html>
"""
        (HERE / f'{s["id"]}.html').write_text(doc, encoding="utf-8")
        print(f'Generated {s["id"]}.html')

if __name__ == "__main__":
    build()
