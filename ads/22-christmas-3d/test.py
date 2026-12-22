from klib import *; import time
reset(); setup(1080,900,48); world(); snow(80,.4)
X=[-9,-4.6,-.8,3.0,8.2]
for (n,f),x in zip(PRODUCTS.items(),X): f().location=(x,0,0)
light('AREA',(-9,-12,14),(0,0,4),2600,'#fff0df',7,10); light('AREA',(12,6,10),(0,0,4),2200,'#b98cff',5,9); light('AREA',(-12,8,8),(0,0,4),1500,'#ffb8dd',4,8)
c=camera(26,8); look(c,(0,-40,9),(0,0,5))
s=bpy.context.scene; s.render.filepath='/tmp/claude-0/s/480850764285/scratchpad/t.jpg'; t=time.time(); bpy.ops.render.render(write_still=True); print('TIME',time.time()-t)
