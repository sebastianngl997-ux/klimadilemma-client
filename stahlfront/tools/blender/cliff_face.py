# Frontal gerenderte, nahtlose Felswand-Textur für die Iso-Klippen:
#   blender -b -P cliff_face.py -- <theme wueste|gras|winter> <out.png>
# Bild 768x64: Breite = 12 Felder entlang der Kante, Höhe = eine Höhenstufe (Zeile 0 = Abbruchkante, Zeile 63 = Fuß).
import bpy,bmesh,math,sys
from mathutils import noise,Vector
th,out=sys.argv[sys.argv.index('--')+1:][:2]
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene
L=12.0;H=1.0
def pn(u,v,f,seed=0.0):
    a=2*math.pi*u/L;R=f*L/(2*math.pi);return noise.noise(Vector((R*math.cos(a),R*math.sin(a),v*f+seed)))
NU,NV=1536,160
me=bpy.data.meshes.new('w');ob=bpy.data.objects.new('w',me);sc.collection.objects.link(ob);bm=bmesh.new();rows=[]
for j in range(NV+1):
    z=-.15+(H+.3)*j/NV;row=[]
    for i in range(NU+1):
        u=L*i/NU
        r1=pn(u,z*.06,3.2,1);r2=pn(u,z*.1,7.5,2)
        col=(1-abs(r1))**3*.2+(1-abs(r2))**4*.1                            # senkrechte Rippen mit scharfen Graten
        blk=math.floor((z+pn(u,0,1.3,3)*.3)*4)/4*pn(u,0,2,7)*.16              # Blockstufen
        led=max(0,math.sin(z*11+pn(u,0,1.1,8)*3))**6*.05                  # waagerechte Absätze
        y=col*.8+blk+led+pn(u,z*.5,18,5)*.015
        if z>H-.06: y+= (z-(H-.06))*1.2                                  # Abbruchkante kragt leicht vor
        if z<.12: y+=(.12-z)*.9+max(0,pn(u,z,8,6))*.12                    # Schuttfuß
        row.append(bm.verts.new((u,-y,z)))
    rows.append(row)
for j in range(NV):
    for i in range(NU):bm.faces.new((rows[j][i],rows[j][i+1],rows[j+1][i+1],rows[j+1][i]))
bm.to_mesh(me);bm.free()
for p in me.polygons:p.use_smooth=True
PAL={'wueste':((.05,.04,.03),(.42,.33,.23),(.62,.52,.38)),'gras':((.04,.04,.035),(.32,.31,.28),(.5,.5,.42)),'winter':((.08,.09,.11),(.5,.55,.62),(.92,.94,.97))}[th]
m=bpy.data.materials.new('m');m.use_nodes=True;N=m.node_tree.nodes;Lk=m.node_tree.links;bs=N['Principled BSDF'];bs.inputs['Roughness'].default_value=1
tc=N.new('ShaderNodeTexCoord');n1=N.new('ShaderNodeTexNoise');n1.inputs['Scale'].default_value=3;n1.inputs['Detail'].default_value=14;Lk.new(tc.outputs['Object'],n1.inputs['Vector'])
cr=N.new('ShaderNodeValToRGB');e=cr.color_ramp.elements;e[0].position=.25;e[0].color=PAL[0]+(1,);e[1].position=.6;e[1].color=PAL[1]+(1,);Lk.new(n1.outputs['Fac'],cr.inputs[0])
geo=N.new('ShaderNodeNewGeometry');sp=N.new('ShaderNodeSeparateXYZ');Lk.new(geo.outputs['Normal'],sp.inputs[0])
up=N.new('ShaderNodeValToRGB');ue=up.color_ramp.elements;ue[0].position=.35;ue[0].color=(0,0,0,1);ue[1].position=.7;ue[1].color=(1,1,1,1);Lk.new(sp.outputs[2],up.inputs[0])
mx=N.new('ShaderNodeMixRGB');Lk.new(up.outputs['Color'],mx.inputs[0]);Lk.new(cr.outputs['Color'],mx.inputs[1]);mx.inputs[2].default_value=PAL[2]+(1,)   # nach oben gewandte Flächen hell (Sand/Schnee)
Lk.new(mx.outputs[0],bs.inputs['Base Color'])
bmp=N.new('ShaderNodeBump');bmp.inputs['Strength'].default_value=.6;bmp.inputs['Distance'].default_value=.02;Lk.new(n1.outputs['Fac'],bmp.inputs['Height']);Lk.new(bmp.outputs[0],bs.inputs['Normal'])
ob.data.materials.append(m)
sun=bpy.data.lights.new('s','SUN');sun.energy=3.4;sun.angle=.05;so=bpy.data.objects.new('s',sun);sc.collection.objects.link(so);so.rotation_euler=(math.radians(55),0,math.radians(-25))
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[1].default_value=.5
cam=bpy.data.cameras.new('c');cam.type='ORTHO';cam.ortho_scale=L;co=bpy.data.objects.new('c',cam);sc.collection.objects.link(co);sc.camera=co
co.rotation_euler=(math.radians(90),0,0);co.location=(L/2,-5,H/2)
sc.render.resolution_x=1536;sc.render.resolution_y=128;sc.view_settings.view_transform='Standard'
sc.render.engine='CYCLES';sc.cycles.samples=40;sc.cycles.use_denoising=False;sc.render.filepath=out+'.raw.png';bpy.ops.render.render(write_still=True)
from PIL import Image
Image.open(out+'.raw.png').convert('RGB').resize((768,64),Image.LANCZOS).save(out)
