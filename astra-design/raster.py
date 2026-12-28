"""Read one complete SVG per line. Write opaque BGRA frames."""
import ctypes as c,sys
D,I,P,S=c.c_double,c.c_int,c.c_void_p,c.c_char_p
def bind(lib,name,ret,*args):
 fn=getattr(lib,name)
 fn.argtypes=args;fn.restype=ret
 return fn
C=c.CDLL('libcairo.so.2');R=c.CDLL('librsvg-2.so.2')
surf=bind(C,'cairo_image_surface_create_for_data',P,P,I,I,I,I)
ctx=bind(C,'cairo_create',P,P)
new=bind(R,'rsvg_handle_new_from_data',P,S,c.c_size_t,P)
paint=bind(R,'rsvg_handle_render_cairo',I,P,P)
free=bind(R,'g_object_unref',None,P)
data=c.create_string_buffer(1080*1920*4);surface=surf(data,0,1080,1920,4320);cr=ctx(surface)
for line in sys.stdin.buffer:
 h=new(line,len(line),None)
 if not h or not paint(h,cr):raise RuntimeError('Invalid SVG')
 free(h)
 sys.stdout.buffer.write(data)
