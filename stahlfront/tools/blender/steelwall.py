# Stahl-Panzermauer (Trapezprofil, Rippen auf den Feldgrenzen, Laufgitter oben) und Mauertürme mit aufgesetzter Waffe.
#   KK_TEX=<texturordner> blender -b -P steelwall.py -- <ausgabeordner> [wall] [sock] [nur=<name>]
# wall: iso_wall_<x|y><0,1,2,a,b,c,d,s> wie modules.py (gleiche Stückregeln, nahtlos aneinander)
# sock: iso_sk_<waffe>_<x|y>: Turmblock in Mauerrichtung + Waffenkopf (tur, mort, sam, gat, mg)
import sys,os,json,math
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import bpy,bmesh
from iso_lib import *
ARMOR['steelw']=((.25,.27,.27),'metal_plate_02',1.2)
ARMOR['steelfr']=((.15,.16,.16),'metal_plate_02',0)
ARMOR['steellt']=((.55,.56,.55),'metal_plate_02',0)
ARMOR['steeldk']=((.2,.21,.2),'rusty_metal_02',0)
ORI='x'
def place(o):
    if ORI=='y':x,y=o.location.x,o.location.y;o.location.x,o.location.y=-y,-x;o.rotation_euler.z+=math.pi/2
    return o
def prism(prof,a,b,m,bev=.008):
    """Profil [(y,z)...] (y quer zur Mauer, Felder) entlang x von a bis b ausziehen"""
    me=bpy.data.meshes.new('p');bm=bmesh.new()
    T=(lambda x,y,z:(-y,-x,z)) if ORI=='y' else (lambda x,y,z:(x,y,z))   # wie place(): Spiegelung an der Diagonale direkt auf die Ecken
    v0=[bm.verts.new(T(a,y,z)) for y,z in prof];v1=[bm.verts.new(T(b,y,z)) for y,z in prof];n=len(prof)
    bm.faces.new(v0[::-1]);bm.faces.new(v1)
    for i in range(n):j=(i+1)%n;bm.faces.new((v0[i],v0[j],v1[j],v1[i]))
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(me);bm.free()
    o=bpy.data.objects.new('p',me);bpy.context.scene.collection.objects.link(o);bpy.context.view_layer.objects.active=o
    o.data.materials.append(M(m))
    if bev:bv=o.modifiers.new('b','BEVEL');bv.width=bev;bv.segments=2;bv.limit_method='ANGLE'
    return o
def sym(half):   # halbes Profil (y>=0, von unten nach oben) spiegeln -> geschlossenes Profil
    return [(-y,z) for y,z in half]+[(y,z) for y,z in half[::-1]]
BODY=sym([(.25,0),(.25,.06),(.23,.07),(.16,.5),(.15,.5),(.15,.82)])
STRIPE=sym([(.158,.64),(.158,.7)])
RIB=sym([(.262,0),(.262,.065),(.242,.075),(.172,.5),(.163,.5),(.163,.835)])
H=.82
def wl(piece):
    return {'a':(0,.5),'b':(-.5,0),'c':(0,.5),'d':(-.5,0),'s':(-.34,.34)}.get(piece,(-.5,.5))
def bx(gx,gy,z,sx,sy,sz,m,bev=.008):return place(box(gx,gy,z,sx,sy,sz,m,bev=bev))
def cy(gx,gy,z,r,h,m,axis='z',seg=16,bev=.004):return place(cyl(gx,gy,z,r,h,m,axis=axis,seg=seg,bev=bev))
def beacon(x,y,z):
    cy(x,y,z,.022,.02,'steeldk');cy(x,y,z+.02,.018,.03,'fire',seg=12,bev=0)
def rail(a,b,y):
    for x in [a+.04]+[i*.25 for i in range(-2,3) if a+.06<i*.25<b-.06]+[b-.04]:cy(x,y,H+.02,.008,.1,'steel',seg=6,bev=0)
    for z in(H+.07,H+.115):
        o=cy((a+b)/2,y,z,.007,b-a-.06,'steel',axis='x',seg=6,bev=0)
def wall_run(a,b,k=0,ends=(),rail_on=True):
    prism(BODY,a,b,'steelw')
    prism(STRIPE,a+.01,b-.01,'steellt',bev=.003)
    # Laufgitter und Brüstung oben
    bx((a+b)/2,0,H,b-a-.02,.26,.012,'steeldk',bev=0)
    for s in(-1,1):bx((a+b)/2,s*.14,H,b-a-.01,.025,.06,'steelw',bev=.004)
    # waagerechte Leitung auf der Schräge, Klappen je Variante
    for s in(-1,1):cy((a+b)/2,s*.205,.2,.012,b-a-.04,'steeldk',axis='x',seg=8,bev=0)
    if k==1 and a<=-.12 and b>=.12:
        for s in(-1,1):bx(0,s*.152,.3,.14,.01,.16,'steeldk',bev=.003)
    if k==2 and a<=-.1 and b>=.1:
        for s in(-1,1):bx(.05,s*.153,.74,.18,.01,.05,'steeldk',bev=.002)
    if rail_on and b-a>.3:rail(a,b,.12)
    for e in ends:   # Endkappe: Klammerblock + Warnleuchte
        prism(RIB,e-.045,e+.045,'steelw',bev=.008)
        for s in(-1,1):beacon(e,s*.12,.835)
def wall(piece):
    k=int(piece) if piece.isdigit() else 0;lo,hi=wl(piece)
    ends={'a':(lo+.04,),'b':(hi-.04,),'s':(lo+.04,hi-.04)}.get(piece,())
    wall_run(lo,hi,k,ends)
    if piece.isdigit() or piece in'bd':   # Rippe auf der Feldgrenze zum hinteren Nachbarn (verdeckt die Naht)
        prism(RIB,-.535,-.465,'steelw',bev=.006)
    if piece in'cd':bx(0,0,0,.36,.36,.835,'steelw',bev=.01)
# ---------- Waffenköpfe auf dem Turmblock ----------
def tower():
    wall_run(-.5,-.3,rail_on=False);wall_run(.3,.5,rail_on=False)
    oc=sym([(.3,0),(.3,.07),(.28,.08),(.21,.52),(.2,.52),(.2,.92)])
    prism(oc,-.32,.32,'steelw',bev=.012)
    prism(sym([(.205,.7),(.205,.76)]),-.31,.31,'steellt',bev=.003)
    bx(0,.2,.25,.16,.012,.2,'steeldk',bev=.003)
    cy(0,0,.92,.19,.05,'steeldk',seg=28)   # Drehkranz
    return .97
def rot(objs,deg):
    for o in objs:
        x,y=o.location.x,o.location.y;c,s=math.cos(math.radians(deg)),math.sin(math.radians(deg))
        o.location.x,o.location.y=x*c-y*s,x*s+y*c;o.rotation_euler.z+=math.radians(deg)
def head(kind,z):
    before=set(bpy.context.scene.objects)
    if kind=='tur':
        box(0,0,z,.36,.3,.16,'steelw',bev=.03);box(-.02,0,z+.16,.24,.22,.04,'steelw',bev=.015);dome(-.08,-.05,z+.2,.045,'steel')
        cyl(.2,0,z+.09,.035,.24,'steelw',axis='x');cyl(.48,0,z+.09,.022,.36,'steel',axis='x',seg=12);cyl(.67,0,z+.09,.032,.05,'steeldk',axis='x',seg=12)
        cyl(.14,-.12,z+.12,.025,.08,'glass',axis='x',seg=10)
    elif kind=='mort':
        box(-.04,0,z,.32,.32,.18,'steelw',bev=.03);box(-.04,0,z+.15,.32,.32,.025,'steellt',bev=.005)
        for s in(-1,1):box(.04,s*.12,z+.18,.16,.06,.12,'steelw',bev=.015)
        t=cyl(.1,0,z+.2,.07,.34,'steelw',axis='x',seg=20);t.rotation_euler=(0,math.radians(90-50),0);t.location=(.12,0,z+.28)
        t2=cyl(.1,0,z+.2,.055,.02,'dark',axis='x',seg=20);t2.rotation_euler=(0,math.radians(90-50),0);t2.location=(.22,0,z+.41)
    elif kind=='sam':
        box(-.02,0,z,.3,.28,.16,'steelw',bev=.03)
        for s in(-1,1):
            box(.02,s*.17,z+.04,.18,.07,.1,'steelw',bev=.015)
            b=cyl(.3,s*.17,z+.1,.016,.42,'steel',axis='x',seg=10);b.rotation_euler=(0,math.radians(90-28),0);b.location=(.24,-s*.17,z+.2)
        cyl(-.06,0,z+.16,.012,.08,'steel',seg=8);d=cyl(-.06,0,z+.26,.09,.012,'steellt',seg=20);d.rotation_euler=(math.radians(70),0,0)
    elif kind=='gat':
        box(-.04,0,z,.28,.3,.2,'steelw',bev=.03)
        for s in(-1,1):
            cyl(.25,s*.07,z+.1,.026,.4,'steeldk',axis='x',seg=12);cyl(.44,s*.07,z+.1,.032,.06,'steel',axis='x',seg=12)
        for s in(-1,1):cyl(0,s*.38,z-.05,.06,.18,'steelw',axis='y',seg=16)
    elif kind=='mg':
        box(-.02,0,z,.24,.24,.15,'steelw',bev=.03);box(-.02,0,z+.15,.2,.2,.03,'steellt',bev=.006)
        for i in range(6):
            a=i*math.pi/3;cyl(.28,math.cos(a)*.025,z+.08+math.sin(a)*.025,.009,.3,'steeldk',axis='x',seg=6,bev=0)
        cyl(.15,0,z+.08,.04,.06,'steel',axis='x',seg=12);cyl(.42,0,z+.08,.04,.03,'steel',axis='x',seg=12)
    new=[o for o in bpy.context.scene.objects if o not in before]
    for o in new:o.location.x*=1.45;o.location.y*=1.45;o.location.z=z+(o.location.z-z)*1.45;o.scale=tuple(v*1.45 for v in o.scale)
    rot(new,30)   # Rohr schräg nach vorn rechts (zur Kamera)
    for o in new:place(o) if ORI=='y' else None
def sock(kind):
    z=tower();head(kind,z)
if __name__=='__main__':
    a=sys.argv[sys.argv.index('--')+1:];out=a[0];kinds=[k for k in a[1:] if '=' not in k] or['wall','sock']
    only=[k.split('=')[1] for k in a[1:] if k.startswith('nur=')];os.makedirs(out,exist_ok=True)
    mf=os.path.join(out,'meta.json');meta=json.load(open(mf)) if os.path.exists(mf) else {}
    jobs=[]
    if 'wall' in kinds:jobs+=[('iso_wall_%s%s'%(o,p),o,lambda p=p:wall(p)) for o in'xy' for p in['0','1','2','a','b','c','d']+(['s'] if o=='x' else [])]
    if 'sock' in kinds:jobs+=[('iso_sk_%s_%s'%(w,o),o,lambda w=w:sock(w)) for w in['tur','mort','sam','gat','mg'] for o in'xy']
    for name,o,fn in jobs:
        if only and not any(q in name for q in only):continue
        reset();ORI=o;bpy.context.scene.cycles.samples=int(os.environ.get('KK_SAMPLES','48'));fn();render(name,out,meta)
    json.dump(meta,open(mf,'w'),indent=0)
