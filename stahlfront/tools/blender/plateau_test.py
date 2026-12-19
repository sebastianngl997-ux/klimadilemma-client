import bpy,bmesh,math
from mathutils import noise,Vector
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
N=520;S=20.0;H=1.9
def nz(x,y,z=0):return noise.noise(Vector((x,y,z)))
def sstep(a,b,v):t=max(0,min(1,(v-a)/(b-a)));return t*t*(3-2*t)
me=bpy.data.meshes.new('t');ob=bpy.data.objects.new('t',me);sc.collection.objects.link(ob)
bm=bmesh.new();vs=[]
for j in range(N+1):
    row=[]
    for i in range(N+1):
        x=-S/2+S*i/N;y=-S/2+S*j/N
        # Kantenverlauf mit grober und feiner Zackung (Felssäulen springen vor und zurück)
        ang=math.atan2(y+1,x-1)
        d=math.hypot((x-1)/7.2,(y+1)/5.4)+nz(x*.22,y*.22)*.30+nz(x*1.6,y*1.6,4)*.035+nz(x*5,y*5,8)*.012
        ox,oy=(x-1)/7.2,(y+1)/5.4;ol=math.hypot(ox,oy)+1e-6;north=max(0,oy/ol);side=abs(ox/ol)
        wd=.012+.42*north**1.2+.06*side          # Süden senkrecht, Norden als Felsböschung
        t=1-sstep(1-wd*.3,1+wd,d)
        z=H*t
        # Abbruchkante: unruhiger Felskranz direkt an der Oberkante
        rim=sstep(.955,.99,d)*(1-sstep(.99,1.0+wd*.4,d))
        z+=rim*max(0,abs(nz(x*7,y*7,2))*.22-.02)
        # Geröll am Fuß
        foot=sstep(1.0+wd,1.03+wd,d)*(1-sstep(1.05+wd,1.16+wd,d))
        z+=foot*max(0,nz(x*7,y*7,6)-.15)*.45
        # Rampe: gerade Schräge vom Talboden bis zur Oberkante, seitlich weich in die Wand übergehend
        rx=abs(x-1.0)
        if rx<1.7:
            inr=1-sstep(.85,1.7,rx);yb=-1-5.4-0.9;ln=3.4
            zr=H*max(0,min(1,(y-yb)/ln))
            if y>yb-.3 and y<yb+ln+1.2: z=z*(1-inr)+zr*inr
        z+=nz(x*.5,y*.5,1)*.05+nz(x*2.5,y*2.5,9)*.015
        row.append(bm.verts.new((x,y,z)))
    vs.append(row)
for j in range(N):
    for i in range(N):bm.faces.new((vs[j][i],vs[j][i+1],vs[j+1][i+1],vs[j+1][i]))
bm.to_mesh(me);bm.free()
for p in me.polygons:p.use_smooth=True
m=bpy.data.materials.new('m');m.use_nodes=True;nt=m.node_tree;Nd=nt.nodes;L=nt.links
bs=Nd['Principled BSDF'];bs.inputs['Roughness'].default_value=1.0;bs.inputs['Specular IOR Level'].default_value=.1
tc=Nd.new('ShaderNodeTexCoord');mp=Nd.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(9,9,1.1);L.new(tc.outputs['Object'],mp.inputs[0])
geo=Nd.new('ShaderNodeNewGeometry');sep=Nd.new('ShaderNodeSeparateXYZ');L.new(geo.outputs['Normal'],sep.inputs[0])
cr=Nd.new('ShaderNodeValToRGB');cr.color_ramp.elements[0].position=.62;cr.color_ramp.elements[1].position=.9;L.new(sep.outputs[2],cr.inputs[0])
# Fels: senkrechte Streifen (gestreckte Noise in z) + Klüfte
n1=Nd.new('ShaderNodeTexNoise');n1.inputs['Scale'].default_value=1.0;n1.inputs['Detail'].default_value=14;n1.inputs['Roughness'].default_value=.62;L.new(mp.outputs[0],n1.inputs['Vector'])
rk=Nd.new('ShaderNodeValToRGB');e=rk.color_ramp.elements;e[0].position=.35;e[0].color=(.03,.025,.02,1);e[1].position=.7;e[1].color=(.24,.2,.16,1);L.new(n1.outputs['Fac'],rk.inputs[0])
n2=Nd.new('ShaderNodeTexNoise');n2.inputs['Scale'].default_value=7;n2.inputs['Detail'].default_value=12
sd=Nd.new('ShaderNodeValToRGB');e=sd.color_ramp.elements;e[0].color=(.20,.135,.075,1);e[1].color=(.36,.26,.155,1);L.new(n2.outputs['Fac'],sd.inputs[0])
n4=Nd.new('ShaderNodeTexNoise');n4.inputs['Scale'].default_value=1.3;n4.inputs['Detail'].default_value=6
pr=Nd.new('ShaderNodeValToRGB');e=pr.color_ramp.elements;e[0].position=.5;e[0].color=(1,1,1,1);e[1].position=.62;e[1].color=(.62,.58,.55,1);L.new(n4.outputs['Fac'],pr.inputs[0])
vo=Nd.new('ShaderNodeTexVoronoi');vo.feature='DISTANCE_TO_EDGE';vo.inputs['Scale'].default_value=.22;wn=Nd.new('ShaderNodeTexNoise');wn.inputs['Scale'].default_value=.35;wn.inputs['Detail'].default_value=4;L.new(tc.outputs['Object'],wn.inputs['Vector'])
wm=Nd.new('ShaderNodeVectorMath');wm.operation='MULTIPLY_ADD';wm.inputs[1].default_value=(2.2,2.2,2.2);L.new(wn.outputs['Color'],wm.inputs[0]);L.new(tc.outputs['Object'],wm.inputs[2])
L.new(wm.outputs[0],vo.inputs['Vector'])
ck=Nd.new('ShaderNodeValToRGB');e=ck.color_ramp.elements;e[0].position=.0;e[0].color=(.62,.58,.54,1);e[1].position=.012;e[1].color=(1,1,1,1);L.new(vo.outputs['Distance'],ck.inputs[0])
g1=Nd.new('ShaderNodeMixRGB');g1.blend_type='MULTIPLY';g1.inputs[0].default_value=1;L.new(sd.outputs['Color'],g1.inputs[1]);L.new(pr.outputs['Color'],g1.inputs[2])
g2=Nd.new('ShaderNodeMixRGB');g2.blend_type='MULTIPLY';g2.inputs[0].default_value=1;L.new(g1.outputs[0],g2.inputs[1]);L.new(ck.outputs['Color'],g2.inputs[2])
mx=Nd.new('ShaderNodeMixRGB');L.new(cr.outputs['Color'],mx.inputs[0]);L.new(rk.outputs['Color'],mx.inputs[1]);L.new(g2.outputs[0],mx.inputs[2])
# Kanten (konvex) aufhellen: Pointiness
pt=Nd.new('ShaderNodeValToRGB');e=pt.color_ramp.elements;e[0].position=.5;e[0].color=(0,0,0,1);e[1].position=.56;e[1].color=(1,1,1,1);L.new(geo.outputs['Pointiness'],pt.inputs[0])
br=Nd.new('ShaderNodeMixRGB');br.blend_type='SCREEN';L.new(pt.outputs['Color'],br.inputs[0]);L.new(mx.outputs[0],br.inputs[1]);br.inputs[2].default_value=(.13,.11,.08,1);L.new(br.outputs[0],bs.inputs['Base Color'])
bmp=Nd.new('ShaderNodeBump');bmp.inputs['Strength'].default_value=.9;bmp.inputs['Distance'].default_value=.05;L.new(n1.outputs['Fac'],bmp.inputs['Height']);L.new(bmp.outputs[0],bs.inputs['Normal'])
ob.data.materials.append(m)
sun=bpy.data.lights.new('s','SUN');sun.energy=3.2;sun.angle=.05;so=bpy.data.objects.new('s',sun);sc.collection.objects.link(so);so.rotation_euler=(math.radians(42),math.radians(0),math.radians(140))
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;bg=w.node_tree.nodes['Background'];bg.inputs[1].default_value=.55;bg.inputs[0].default_value=(.55,.6,.7,1)
cam=bpy.data.cameras.new('c');cam.type='ORTHO';cam.ortho_scale=17;co=bpy.data.objects.new('c',cam);sc.collection.objects.link(co);sc.camera=co
tilt=math.radians(38.7);co.rotation_euler=(tilt,0,0);co.location=(0,-30*math.sin(tilt),30*math.cos(tilt))
sc.view_settings.view_transform='Standard'
sc.render.engine='CYCLES';sc.cycles.samples=40;sc.cycles.use_denoising=False;sc.render.resolution_x=900;sc.render.resolution_y=700
sc.render.filepath='/tmp/plateau_test.png';bpy.ops.render.render(write_still=True)
