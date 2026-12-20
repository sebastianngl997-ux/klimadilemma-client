# Felsgruppen für Klippen in Iso-Sicht (wie die Klippenstücke in Tiberian Sun): unregelmäßige Säulen und Brocken.
#   blender -b -P rocks.py -- <ausgabeordner>
import sys,os,json,math,random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from iso_lib import *
import iso_lib
from mathutils import noise
def rockmat():
    m=bpy.data.materials.new('rock');m.use_nodes=True;nt=m.node_tree;N=nt.nodes;L=nt.links;bs=N['Principled BSDF'];bs.inputs['Roughness'].default_value=.95
    tc=N.new('ShaderNodeTexCoord');n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=5;n.inputs['Detail'].default_value=12;n.inputs['Roughness'].default_value=.65;L.new(tc.outputs['Object'],n.inputs['Vector'])
    cr=N.new('ShaderNodeValToRGB');e=cr.color_ramp.elements;e[0].position=.3;e[0].color=(.03,.03,.028,1);e[1].position=.75;e[1].color=(.2,.195,.18,1);L.new(n.outputs['Fac'],cr.inputs[0])
    geo=N.new('ShaderNodeNewGeometry');pr=N.new('ShaderNodeValToRGB');pe=pr.color_ramp.elements;pe[0].position=.53;pe[0].color=(0,0,0,1);pe[1].position=.7;pe[1].color=(.55,.55,.55,1);L.new(geo.outputs['Pointiness'],pr.inputs[0])
    mx=N.new('ShaderNodeMixRGB');L.new(pr.outputs['Color'],mx.inputs[0]);L.new(cr.outputs['Color'],mx.inputs[1]);mx.inputs[2].default_value=(.62,.6,.55,1)      # helle Kanten
    sep=N.new('ShaderNodeSeparateXYZ');L.new(geo.outputs['Normal'],sep.inputs[0]);up=N.new('ShaderNodeValToRGB');ue=up.color_ramp.elements;ue[0].position=.8;ue[0].color=(0,0,0,1);ue[1].position=.98;ue[1].color=(.6,.6,.6,1);L.new(sep.outputs[2],up.inputs[0])
    m2=N.new('ShaderNodeMixRGB');m2.inputs[2].default_value=(.42,.4,.36,1);L.new(up.outputs['Color'],m2.inputs[0]);L.new(mx.outputs[0],m2.inputs[1]);L.new(m2.outputs[0],bs.inputs['Base Color'])   # helle Oberseiten
    bmp=N.new('ShaderNodeBump');bmp.inputs['Strength'].default_value=.8;bmp.inputs['Distance'].default_value=.03;L.new(n.outputs['Fac'],bmp.inputs['Height']);L.new(bmp.outputs[0],bs.inputs['Normal']);return m
def rock(gx,gy,z,sx,sy,sz,rm,rn,tilt=.25):
    bpy.ops.mesh.primitive_cube_add(size=1,location=(gx,-gy,z+sz*.45));o=bpy.context.object
    bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.subdivide_edges(bm,edges=bm.edges,cuts=3,use_grid_fill=True);s=rn.random()*50
    for v in bm.verts:
        p=v.co*2.2+Vector((s,s*.7,s*.3));d=noise.noise(p)*.34+noise.noise(p*2.7)*.13;t=v.co.z+.5
        v.co.x*=(1-.2*t)+d;v.co.y*=(1-.18*t)+d*.9;v.co.z+=d*.5+noise.noise(Vector((v.co.x*4+s,v.co.y*4,0)))*.14*(t)
    bm.to_mesh(o.data);bm.free();o.scale=(sx,sy,sz);o.rotation_euler=((rn.random()-.5)*tilt,(rn.random()-.5)*tilt,rn.random()*3.14);o.data.materials.append(rm)
    for p in o.data.polygons:p.use_smooth=False
    return o
def cluster(seed,kind):
    rn=random.Random(seed);rm=rockmat()
    if kind=='cliff':      # Säulenwand: mehrere hohe, schmale Felsen dicht nebeneinander, vorn Brocken
        n=rn.randint(5,8)
        for i in range(n):
            a=rn.random()*6.28;d=rn.random()**.7*.42;h=.5+rn.random()*.55;w=.28+rn.random()*.24;rock(math.cos(a)*d*1.5,math.sin(a)*d,0,w,w*(.7+rn.random()*.5),h,rm,rn,.35)
        for i in range(rn.randint(3,6)):
            a=rn.random()*6.28;d=.45+rn.random()*.4;q=.08+rn.random()*.12;rock(math.cos(a)*d*1.3,math.sin(a)*d,0,q*1.3,q,q,rm,rn,1.2)
    elif kind=='low':      # flache Brockengruppe für Oberkanten und Rückseiten
        for i in range(rn.randint(5,9)):
            a=rn.random()*6.28;d=rn.random()**.6*.55;q=.1+rn.random()*.2;rock(math.cos(a)*d*1.4,math.sin(a)*d,0,q*1.4,q*1.1,q*(.6+rn.random()*.8),rm,rn,1.0)
    else:                  # Gipfel für Felsmassive
        for i in range(rn.randint(4,6)):
            a=rn.random()*6.28;d=rn.random()**.8*.4;h=.8+rn.random()*.8;w=.42+rn.random()*.3;rock(math.cos(a)*d,math.sin(a)*d,0,w,w*(.8+rn.random()*.4),h,rm,rn,.3)
        for i in range(5):
            a=rn.random()*6.28;d=.5+rn.random()*.35;q=.12+rn.random()*.14;rock(math.cos(a)*d,math.sin(a)*d,0,q*1.3,q,q*.9,rm,rn,1.2)
if __name__=='__main__':
    out=sys.argv[sys.argv.index('--')+1];mf=os.path.join(out,'meta.json');meta=json.load(open(mf)) if os.path.exists(mf) else {}
    for kind,cnt in (('cliff',8),('low',4),('peak',4)):
        for i in range(cnt):
            reset();bpy.context.scene.cycles.samples=56;cluster(i*17+{'cliff':1,'low':500,'peak':900}[kind],kind);render('iso_rock_%s%d'%(kind,i),out,meta)
    json.dump(meta,open(mf,'w'),indent=0)
