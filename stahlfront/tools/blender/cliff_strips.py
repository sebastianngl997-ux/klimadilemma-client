# Rendert nahtlose Felswand-Streifen fürs Spiel.
#   blender -b -P cliff_strips.py -- <kind s|n|e|w> <theme wueste|gras|winter> <out.png>
# Ergebnis: 768x64 (Länge 12 Kacheln entlang der Kante, quer: Zeile 0 = Plateaukante, Zeile 63 = Wandfuß).
# Die Geometrie ist entlang der Kante exakt periodisch (Rauschen auf einem Kreis), daher kachelbar.
import bpy,bmesh,math,sys
from mathutils import noise,Vector
a=sys.argv[sys.argv.index('--')+1:];kind,theme,out=a[0],a[1],a[2]
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene
T=math.radians(38.7);H=1.25;L=12.0
K={'s':0.0,'n':.25,'e':.9,'w':.9}[kind]
def pn(u,v,f,seed=0.0):
    a=2*math.pi*u/L;R=f*L/(2*math.pi)
    return noise.noise(Vector((R*math.cos(a),R*math.sin(a),v*f+seed)))
def ss(a,b,x):t=max(0,min(1,(x-a)/(b-a)));return t*t*(3-2*t)
def off(u):return pn(u,0,.45,3)*.22+pn(u,0,1.6,5)*.08+pn(u,0,5,7)*.025
def bump(u,z):  # Vorsprünge der Wand: Säulen (u) + Schichten (z) + Blöcke
    col=pn(u,0,2.6,11)*.07+pn(u,z,6,12)*.03
    st=math.sin(z*14+pn(u,z,1.2,13)*4)*.018
    blk=max(0,pn(u,z,3.2,14))*.09
    return col+st+blk
U0,U1=-3.0,15.0;NU=int((U1-U0)*40)
NG,NF,NT=36,110,30
me=bpy.data.meshes.new('t');ob=bpy.data.objects.new('t',me);sc.collection.objects.link(ob);bm=bmesh.new();rows=[]
for j in range(NG+NF+NT+1):
    row=[]
    for i in range(NU+1):
        u=U0+(U1-U0)*i/NU;o=off(u)
        if j<=NG:   # Boden vor der Wand mit Schutt
            t=j/NG;w0=o+bump(u,0);w=w0-.7*(1-t)**1.6;d=w0-w
            z=max(0,pn(u,w,7,6)-.05)*.5*ss(.42,0,d)*ss(0,.03,d)+ss(.25,0,d)*.06
        elif j<=NG+NF:  # Wandfläche
            t=(j-NG)/NF;z=H*t;w=o+K*z+bump(u,z)*(1-.6*ss(.85,1,t))
        else:          # Plateau mit leicht aufgeworfener Kante
            t=(j-NG-NF)/NT;w1=o+K*H+bump(u,H)*.4;w=w1+.7*t**1.4;d=w-w1
            z=H+ss(.02,0,d-.04)*0+max(0,abs(pn(u,d,8,4))*.12-.02)*ss(.18,0,d)+pn(u,d,3,9)*.015
        row.append(bm.verts.new((u,w,z)))
    rows.append(row)
for j in range(len(rows)-1):
    for i in range(NU):bm.faces.new((rows[j][i],rows[j][i+1],rows[j+1][i+1],rows[j+1][i]))
bm.to_mesh(me);bm.free()
for p in me.polygons:p.use_smooth=True
rot={'s':0,'n':math.pi,'e':math.pi/2,'w':-math.pi/2}[kind];ob.rotation_euler=(0,0,rot)
PAL={'wueste':((.30,.21,.12),(.46,.34,.21),(.06,.045,.03),(.36,.28,.19)),
     'gras':((.13,.18,.06),(.24,.30,.12),(.05,.048,.042),(.30,.28,.25)),
     'winter':((.66,.68,.72),(.88,.9,.93),(.06,.06,.065),(.34,.34,.36))}[theme]
m=bpy.data.materials.new('m');m.use_nodes=True;nt=m.node_tree;Nd=nt.nodes;Lk=nt.links
bs=Nd['Principled BSDF'];bs.inputs['Roughness'].default_value=1.0;bs.inputs['Specular IOR Level'].default_value=.1
tc=Nd.new('ShaderNodeTexCoord');geo=Nd.new('ShaderNodeNewGeometry')
mp=Nd.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(4,4,6);Lk.new(tc.outputs['Object'],mp.inputs[0])
sep=Nd.new('ShaderNodeSeparateXYZ');Lk.new(geo.outputs['Normal'],sep.inputs[0])
cr=Nd.new('ShaderNodeValToRGB');cr.color_ramp.elements[0].position=.6;cr.color_ramp.elements[1].position=.85;Lk.new(sep.outputs[2],cr.inputs[0])
n1=Nd.new('ShaderNodeTexNoise');n1.inputs['Scale'].default_value=1.0;n1.inputs['Detail'].default_value=12;n1.inputs['Roughness'].default_value=.6;Lk.new(mp.outputs[0],n1.inputs['Vector'])
rk=Nd.new('ShaderNodeValToRGB');e=rk.color_ramp.elements;e[0].position=.3;e[0].color=PAL[2]+(1,);e[1].position=.72;e[1].color=PAL[3]+(1,);Lk.new(n1.outputs['Fac'],rk.inputs[0])
n2=Nd.new('ShaderNodeTexNoise');n2.inputs['Scale'].default_value=7;n2.inputs['Detail'].default_value=10
sd=Nd.new('ShaderNodeValToRGB');e=sd.color_ramp.elements;e[0].color=PAL[0]+(1,);e[1].color=PAL[1]+(1,);Lk.new(n2.outputs['Fac'],sd.inputs[0])
mx=Nd.new('ShaderNodeMixRGB');Lk.new(cr.outputs['Color'],mx.inputs[0]);Lk.new(rk.outputs['Color'],mx.inputs[1]);Lk.new(sd.outputs['Color'],mx.inputs[2])
pt=Nd.new('ShaderNodeValToRGB');e=pt.color_ramp.elements;e[0].position=.5;e[0].color=(0,0,0,1);e[1].position=.56;e[1].color=(1,1,1,1);Lk.new(geo.outputs['Pointiness'],pt.inputs[0])
br=Nd.new('ShaderNodeMixRGB');br.blend_type='SCREEN';Lk.new(pt.outputs['Color'],br.inputs[0]);Lk.new(mx.outputs[0],br.inputs[1]);br.inputs[2].default_value=(.16,.13,.09,1);Lk.new(br.outputs[0],bs.inputs['Base Color'])
bmp=Nd.new('ShaderNodeBump');bmp.inputs['Strength'].default_value=.7;bmp.inputs['Distance'].default_value=.04;Lk.new(n1.outputs['Fac'],bmp.inputs['Height']);Lk.new(bmp.outputs[0],bs.inputs['Normal'])
ob.data.materials.append(m)
sun=bpy.data.lights.new('s','SUN');sun.energy=3.4;sun.angle=.05;so=bpy.data.objects.new('s',sun);sc.collection.objects.link(so);so.rotation_euler=(math.radians(42),0,math.radians(140))
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;bg=w.node_tree.nodes['Background'];bg.inputs[1].default_value=.6;bg.inputs[0].default_value=(.55,.6,.7,1)
cam=bpy.data.cameras.new('c');cam.type='ORTHO';co=bpy.data.objects.new('c',cam);sc.collection.objects.link(co);sc.camera=co;co.rotation_euler=(T,0,0)
cT,sT=math.cos(T),math.sin(T)
# Quer-Ausschnitt in Bildschirmkoordinaten (Plateaukante -> Fuß)
if kind=='s':  a0,a1=H*sT,0.0                 # Bildschirm-y: Oberkante oben, Fuß unten
elif kind=='n':ed=H*sT-K*H*cT;a0,a1=ed+.06,ed-.5*cT   # Nordseite: nur die Felskante sichtbar (Plateau unten im Bild)
elif kind=='e':a0,a1=-K*H,0.0                 # Bildschirm-x: Plateau westlich, Fuß östlich
else:          a0,a1=K*H,0.0
lo,hi=min(a0,a1),max(a0,a1);ACR=64
if kind in('s','n'):
    lx=(0,L) if kind=='s' else (-L,0)
    PX=ACR/(hi-lo);rx,ry=int(L*PX),ACR;cx,cy=(lx[0]+lx[1])/2,(lo+hi)/2;cam.ortho_scale=L
else:
    ly=(0,L) if kind=='e' else (-L,0)        # Weltlage längs (y), Bildschirm-y = y*cosT + z*sinT
    PX=ACR/(hi-lo);ry=int(L*cT*PX);rx=ACR;cx=(lo+hi)/2;cy=(ly[0]+ly[1])/2*cT+H*.5*sT;cam.ortho_scale=L*cT
sc.render.resolution_x,sc.render.resolution_y=rx,ry
up=Vector((0,cT,sT));fw=Vector((0,sT,-cT));co.location=Vector((cx,0,0))+up*cy-fw*40
sc.render.film_transparent=True;sc.render.image_settings.color_mode='RGBA';sc.view_settings.view_transform='Standard';sc.render.engine='CYCLES';sc.cycles.samples=40;sc.cycles.use_denoising=False
tmp=out+'.raw.png';sc.render.filepath=tmp;bpy.ops.render.render(write_still=True)
print('RAW',rx,ry,kind)
