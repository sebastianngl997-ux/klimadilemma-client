# Modularer Sandsack-/Mauerbaukasten: kleine Module (Sandsack 1/4 Feld, Mauerblock 1/2 Feld), Reihen im Verband versetzt.
# Jedes Feldstück zeigt genau die Module, deren Mitte im Feld liegt -> beliebig lange Reihen schließen nahtlos an.
#   blender -b -P modules.py -- <ausgabeordner> [sand|wall ...]
# Stücke: x0..x2 / y0..y2 durchgehend (3 Zufallsvarianten), xa/xb ya/yb echte Enden (abgetreppt), xc/xd yc/yd halbe Arme für Ecken/T-Stücke.
import sys,os,json,math,random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import bpy
from iso_lib import *
def place(o,ori):
    if ori=='y':x,y=o.location.x,o.location.y;o.location.x,o.location.y=-y,-x;o.rotation_euler.z+=math.pi/2
def keep(cx,piece,lim):      # lim: (unten, oben) Grenze in Feldkoordinaten je nach Stück
    return lim[0]<=cx<lim[1]
def lims(piece,L,kind):
    if piece in('0','1','2'):return(-.5,.5)
    t=(-.08+L*.06) if kind=='sand' else -.12
    if piece=='a':return(t,.5)
    if piece=='b':return(-.5,-t)
    if piece=='c':return((-.06,.5) if kind=='sand' else (-.18,.5))
    if piece=='d':return((-.5,.06) if kind=='sand' else (-.5,.18))
    u=(.4-L*.07) if kind=='sand' else .36      # Einzelstück, beide Enden fertig
    return(-u,u)
SM=[]
def burlap(name,col):
    m=bpy.data.materials.new(name);m.use_nodes=True;nt=m.node_tree;N=nt.nodes;L=nt.links;bs=N['Principled BSDF'];bs.inputs['Roughness'].default_value=.98
    tc=N.new('ShaderNodeTexCoord');n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=9;n.inputs['Detail'].default_value=10;L.new(tc.outputs['Object'],n.inputs['Vector'])
    cr=N.new('ShaderNodeValToRGB');e=cr.color_ramp.elements;e[0].position=.35;e[0].color=tuple(c*.55 for c in col)+(1,);e[1].position=.7;e[1].color=tuple(c*1.1 for c in col)+(1,);L.new(n.outputs['Fac'],cr.inputs[0])
    geo=N.new('ShaderNodeNewGeometry');pr=N.new('ShaderNodeValToRGB');pe=pr.color_ramp.elements;pe[0].position=.46;pe[0].color=(.35,.33,.3,1);pe[1].position=.54;pe[1].color=(1.15,1.12,1.08,1);L.new(geo.outputs['Pointiness'],pr.inputs[0])
    mx=N.new('ShaderNodeMixRGB');mx.blend_type='MULTIPLY';mx.inputs[0].default_value=.9;L.new(cr.outputs[0],mx.inputs[1]);L.new(pr.outputs[0],mx.inputs[2]);L.new(mx.outputs[0],bs.inputs['Base Color'])
    w=N.new('ShaderNodeTexWave');w.inputs['Scale'].default_value=140;w.inputs['Distortion'].default_value=2;L.new(tc.outputs['Object'],w.inputs['Vector'])
    bp=N.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.35;bp.inputs['Distance'].default_value=.004;L.new(w.outputs['Fac'],bp.inputs['Height']);L.new(bp.outputs[0],bs.inputs['Normal'])
    return m
def sandmats():
    if not SM:
        for i,c in enumerate([(.46,.35,.2),(.4,.31,.18),(.5,.39,.23),(.38,.31,.19),(.34,.27,.16)]):SM.append(burlap('sb%d'%i,c))
    return SM
def sack(x,y,z,L,W,H,m,rot,r):
    bpy.ops.mesh.primitive_cube_add(size=1,location=(x,-y,z+H/2));o=bpy.context.object;o.scale=(L*1.02,W*1.04,H*1.1);o.rotation_euler=(r.uniform(-.06,.06),r.uniform(-.05,.05),-math.radians(rot))
    bpy.ops.object.transform_apply(scale=True);o.data.materials.append(m);b=o.modifiers.new('b','BEVEL');b.width=.032;b.segments=4;s=o.modifiers.new('s','SUBSURF');s.levels=s.render_levels=1
    t=bpy.data.textures.new('t','CLOUDS');t.noise_scale=.06;d=o.modifiers.new('d','DISPLACE');d.texture=t;d.strength=.012;d.texture_coords='GLOBAL'
    bpy.ops.object.shade_smooth();return o
def sand(ori,piece):
    k=int(piece) if piece.isdigit() else 0;ms=sandmats()
    rows=[(0,-.1,0),(0,.1,.125),(1,-.1,.125),(1,.1,0),(2,-.09,0),(2,.09,.125),(3,-.07,.125),(3,.07,0),(4,0,.0625)]   # (Lage, Querversatz, Längsversatz): Verband
    for L,qy,ph in rows:
        lo,hi=lims(piece,L,'sand')
        for i in range(-3,4):
            cx=i*.25+ph
            if not keep(cx,piece,(lo,hi)):continue
            r=random.Random(hash((L,qy,(i+k*4)%12,ori))&0xffff)
            o=sack(cx+r.uniform(-.012,.012),qy+r.uniform(-.012,.012),L*.082,.25*r.uniform(.95,1.04),.17*r.uniform(.94,1.05),.085*r.uniform(.9,1.06),ms[r.randrange(5)],r.uniform(-6,6),r);place(o,ori)
def wlims(piece):
    return {'a':(0,.5),'b':(-.5,0),'c':(0,.5),'d':(-.5,0),'s':(-.32,.32)}.get(piece,(-.5,.5))
def wall(ori,piece):
    # Metallmauer im Stil der Torflügel (gleiche Höhe ~0.95), Teile exakt an der Feldgrenze geschnitten.
    # Enden, Ecken und Einzelstück bekommen einen Pfosten wie die Torpfosten (nur kleiner).
    k=int(piece) if piece.isdigit() else 0;lo,hi=wlims(piece)
    def seg(z,h,w,m,ln=.5,ph=0,gap=.006,bev=.012):
        for i in range(-3,4):
            a,b=i*ln+ph-ln/2,i*ln+ph+ln/2;a,b=max(a,lo),min(b,hi)
            if b-a<.04:continue
            box((a+b)/2,0,z,b-a-gap,w,h,m,bev=bev);place(bpy.context.object,ori)
    seg(0,.07,.34,'conc2',gap=0,bev=.015)                 # Sockel
    seg(.07,.42,.2,'conc',ln=.5,ph=.25)                    # untere Panzerplatten
    seg(.12,.05,.215,'warn',ln=1,gap=0,bev=.005)           # Warnstreifen unten
    seg(.49,.05,.23,'metal',ln=1,gap=0,bev=.01)            # Mittelrippe
    seg(.54,.36,.2,'conc',ln=.5,ph=0)                      # obere Panzerplatten (versetzt)
    seg(.9,.06,.25,'metal',ln=1,gap=0,bev=.012)            # Abschlussschiene
    posts=[]
    if piece in'abcd':posts=[0]
    if piece=='s':posts=[-.32,.32]
    if piece.isdigit() or piece in'bd':                    # Stütze auf der Feldgrenze zum hinteren Nachbarn: verdeckt die Naht (wird nach ihm gezeichnet)
        box(-.5,0,.04,.12,.28,.9,'conc',bev=.012);place(bpy.context.object,ori)
        box(-.5,0,.94,.15,.3,.04,'metal',bev=.008);place(bpy.context.object,ori)
    for px in posts:
        box(px,0,0,.4,.4,.1,'conc2',bev=.015);place(bpy.context.object,ori)
        box(px,0,.1,.32,.32,1.05,'conc',bev=.02);place(bpy.context.object,ori)
        box(px,0,1.15,.36,.36,.07,'team',bev=.012);place(bpy.context.object,ori)
if __name__=='__main__':
    a=sys.argv[sys.argv.index('--')+1:];out=a[0];kinds=a[1:] or['sand','wall'];os.makedirs(out,exist_ok=True)
    mf=os.path.join(out,'meta.json');meta=json.load(open(mf)) if os.path.exists(mf) else {}
    for kd in kinds:
        for ori in'xy':
            for pc in['0','1','2','a','b','c','d']+(['s'] if ori=='x' else []):
                reset();SM.clear();bpy.context.scene.cycles.samples=48
                (sand if kd=='sand' else wall)(ori,pc);render('iso_%s_%s%s'%(kd,ori,pc),out,meta)
    json.dump(meta,open(mf,'w'),indent=0)
