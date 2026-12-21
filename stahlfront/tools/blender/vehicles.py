# Fahrzeuge in Blender nachbauen (kostenloser Weg statt Bild->3D-KI): Wanne und Turm getrennt,
# Rendern in N Richtungen mit derselben Iso-Kamera wie die Gebäude.
#   blender -b -P vehicles.py -- <ausgabeordner> <name> [richtungen=16]
import sys,os,json,math
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import bpy
from iso_lib import *
def grab(before):return [o for o in bpy.context.scene.objects if o.type=='MESH' and o.name not in before and not o.is_shadow_catcher]
def names():return {o.name for o in bpy.context.scene.objects}
def wheel_row(x0,x1,y,n,r,z):
    for i in range(n):x=x0+(x1-x0)*i/(n-1);cyl(x,y,z-r,r,.07,'dark',axis='y',seg=16,bev=.008);cyl(x,y+(.036 if y>0 else -.036),z-r*.45,r*.45,.01,'metal',axis='y',seg=12,bev=0)
def tracks(L,W,h=.13):
    for s in(-1,1):
        y=s*(W/2-.07)
        box(0,y,.0,L,.14,h,'dark',bev=.03)                       # Kettenband
        wheel_row(-L/2+.1,L/2-.1,y+s*.072,5,.055,.12)              # Laufrollen außen sichtbar
        box(0,y,h,L*.96,.16,.03,'armor2',bev=.01)                  # Kettenabdeckung
def tank():
    L,W=.92,.58
    b=names();tracks(L,W)
    prism(0,0,.13,L*.86,W-.2,.14,ins=(.08,.14,.02,.02),m='armor')  # Wanne mit Bugschräge
    box(-.34,0,.27,.12,.3,.05,'armor2');vent(-.33,0,.32,.1)       # Motordeck
    for s in(-1,1):box(.05,s*.25,.16,.5,.05,.1,'armor',bev=.01)   # Seitenschürzen
    box(.38,.0,.2,.04,.22,.03,'warn',bev=0)
    hull=grab(b)
    b=names()
    prism(.0,0,.27,.4,.34,.13,ins=(.06,.12,.06,.06),m='armor')    # Turm
    cyl(.2,0,.32,.035,.42,'metal',axis='x',seg=14,bev=.006);bpy.context.object.location.x=.2+.21
    cyl(.62,0,.32,.045,.07,'metal',axis='x',seg=14,bev=.006)      # Mündungsbremse
    cyl(-.05,.08,.4,.06,.03,'armor2',seg=14);hatch(-.05,-.08,.4,'s',.08,.08) if False else box(-.06,-.08,.4,.09,.09,.02,'armor2')
    for s in(-1,1):
        for k in range(3):cyl(.1,s*(.15+k*.025),.33,.012,.05,'dark',axis='x',seg=8,bev=0)
    box(-.17,.1,.4,.008,.008,.22,'dark',bev=0)                    # Antenne
    tur=grab(b);return hull,tur
V={'tank':tank}
if __name__=='__main__':
    a=sys.argv[sys.argv.index('--')+1:];out=a[0];nm=a[1];N=int(a[2]) if len(a)>2 else 16;os.makedirs(out,exist_ok=True)
    mf=os.path.join(out,'meta.json');meta=json.load(open(mf)) if os.path.exists(mf) else {}
    reset();bpy.context.scene.cycles.samples=48;hull,tur=V[nm]()
    piv=bpy.data.objects.new('piv',None);bpy.context.scene.collection.objects.link(piv)
    for o in hull+tur:o.parent=piv
    for i in range(N):
        piv.rotation_euler.z=-2*math.pi*i/N      # Richtung i: 0 = Osten, im Uhrzeigersinn wie im Spiel
        render('veh_%s_%02d'%(nm,i),out,meta)
    json.dump(meta,open(mf,'w'),indent=0)
