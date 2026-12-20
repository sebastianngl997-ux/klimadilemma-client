# Alle Gebäude in Iso-Sicht rendern:  blender -b -P buildings.py -- <ausgabeordner> [name ...]
import sys,os,json,math,random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from iso_lib import *
from iso_lib import DAMAGE
B={}

def ruinwall(x0,y0,x1,y1,h,m,t=.09,seed=1,keep=(1,1),holes=()):
    """Bruchwand als zusammenhängendes, aufgerautes Netz: fließende Bruchlinie mit Ausbrüchen, Löcher für Fenster/Türen."""
    import random as _r;from mathutils import noise as _n;rn=_r.Random(seed);L=math.hypot(x1-x0,y1-y0);ang=math.atan2(y1-y0,x1-x0)
    NU=max(16,int(L/.025));NZ=40;brk=[(rn.uniform(.2,.8),rn.uniform(.12,.3),rn.uniform(.3,.6)) for _ in range(rn.randint(1,2))];sd=rn.random()*100
    def top(u):
        z=h*(keep[0]*(1-u)+keep[1]*u)+h*(_n.noise(Vector((u*L*2.2+sd,0,0)))*.16+_n.noise(Vector((u*L*9+sd,3,0)))*.05)
        for c,w,d in brk:
            q=abs(u-c)/w
            if q<1:z-=h*d*(1-q)**1.4
        return max(.08,z)
    bm=bmesh.new();V=[]
    for i in range(NU+1):
        u=i/NU;tz=top(u);row=[]
        for j in range(NZ+1):
            z=tz*j/NZ;lx=u*L;row.append(bm.verts.new((x0+math.cos(ang)*lx,-(y0+math.sin(ang)*lx),z)))
        V.append(row)
    for i in range(NU):
        for j in range(NZ):
            uc=(i+.5)/NU;zc=top(uc)*(j+.5)/NZ
            if any(abs(uc-hh[0])*L<hh[1]/2+_n.noise(Vector((uc*30,zc*30,sd)))*.03 and hh[2]<zc<hh[2]+hh[3]+_n.noise(Vector((zc*30,uc*30,sd)))*.03 for hh in holes):continue
            bm.faces.new((V[i][j],V[i+1][j],V[i+1][j+1],V[i][j+1]))
    me=bpy.data.meshes.new('w');bm.to_mesh(me);bm.free();o=bpy.data.objects.new('w',me);bpy.context.scene.collection.objects.link(o);o.data.materials.append(M(m))
    so=o.modifiers.new('s','SOLIDIFY');so.thickness=t;so.offset=0
    rough(o,.028)
    u=min(range(NU+1),key=lambda i:top(i/NU))/NU;cx,cy=x0+(x1-x0)*u,y0+(y1-y0)*u
    rubble(cx-math.sin(ang)*.18,cy+math.cos(ang)*.18,.35,int(10+h*14),m,seed+7,.08)
    return o
def rough(o,st=.02,sc=.06):
    """Kanten und Flächen aufrauen: unterteilen und mit Rauschen verschieben (keine geraden Kanten)"""
    if not any(md.type=='SUBSURF' for md in o.modifiers):sub=o.modifiers.new('u','SUBSURF');sub.subdivision_type='SIMPLE';sub.levels=sub.render_levels=3
    tx=bpy.data.textures.new('n','CLOUDS');tx.noise_scale=sc;tx.noise_depth=2;d=o.modifiers.new('r','DISPLACE');d.texture=tx;d.strength=st;d.texture_coords='GLOBAL'
def roughall(st=.02):
    for o in list(bpy.context.scene.objects):
        if o.type=='MESH' and not o.is_shadow_catcher and not any(md.type=='DISPLACE' for md in o.modifiers):
            for md in list(o.modifiers):
                if md.type=='BEVEL':o.modifiers.remove(md)
            rough(o,st)
def bld(f):B[f.__name__]=f;return f
def walls(cx,cy,sx,sy,h,m,t=.08,gaps=()):
    """vier Außenwände eines Hauses; gaps: Seiten, die fehlen ('n','s','e','w')"""
    if 'n' not in gaps:box(cx,cy-sy/2+t/2,0,sx,t,h,m)
    if 's' not in gaps:box(cx,cy+sy/2-t/2,0,sx,t,h,m)
    if 'w' not in gaps:box(cx-sx/2+t/2,cy,0,t,sy,h,m)
    if 'e' not in gaps:box(cx+sx/2-t/2,cy,0,t,sy,h,m)
def windows(cx,cy,sx,sy,z,n,m='dark',w=.14,hh=.2,sides='se'):
    for i in range(n):
        f=(i+.5)/n-.5
        if 's' in sides:box(cx+f*sx*.86,cy+sy/2+.005,z,w,.03,hh,m,bev=0)
        if 'e' in sides:box(cx+sx/2+.005,cy+f*sy*.86,z,.03,w,hh,m,bev=0)
@bld
def civ3():   # Kirchenruine 2x3 nach Bombentreffer: Turm mit abgebrochener Krone, dachloses Schiff, Schuttberg, angelehnte Balken
    box(0,-1.0,0,.78,.78,1.65,'stone')
    for (ax,ay,bx,by,sd,kp) in ((-.39,-1.39,.39,-1.39,41,(.9,.35)),(.39,-1.39,.39,-.61,42,(.4,1)),(.39,-.61,-.39,-.61,43,(1,.5)),(-.39,-.61,-.39,-1.39,44,(.6,.95))):
        ruinwall(ax,ay,bx,by,.75,'stone',t=.12,seed=sd,keep=kp,holes=[(.5,.16,.15,.32)] if sd in (42,43) else ()).location.z+=1.65
    windows(0,-1.0,.78,.78,.7,1,w=.12,hh=.26)
    ruinwall(-.75,-.6,-.75,1.35,1.3,'stone',t=.1,seed=31,keep=(1,.8),holes=[(.3,.2,.35,.5),(.68,.2,.35,.5)])
    ruinwall(.75,-.6,.75,1.35,1.2,'stone',t=.1,seed=32,keep=(.95,.35),holes=[(.3,.2,.35,.5),(.68,.2,.35,.5)])
    ruinwall(-.75,1.35,.75,1.35,1.8,'stone',t=.1,seed=33,keep=(.75,.3),holes=[(.5,.3,0,.62)])
    box(0,.35,0,1.4,1.9,.03,'soot',bev=0)
    rubble(.1,.5,.6,46,'stone',3,.12);rubble(.45,1.1,.35,14,'stone',5,.1);rubble(-.2,-.1,.3,10,'soot',8,.08)
    # verkohlte Balken liegen auf: ein Ende auf der Mauerkrone, das andere auf dem Schutt/Boden
    pipe([(-.72,-.2,1.1),(-.05,.15,.18)],.035,'soot');pipe([(-.72,.6,1.0),(.0,.9,.12)],.035,'soot');pipe([(.72,-.3,1.05),(.25,.2,.2)],.03,'soot');pipe([(-.3,.3,.08),(.4,.6,.1)],.03,'soot')
    roughall(.022)
@bld
def civ1():   # Wohnhaus-Ruine 2x2
    box(0,0,0,1.6,1.5,.03,'soot',bev=0)
    ruinwall(-.8,-.72,.8,-.72,1.5,'plaster',seed=3,keep=(1,.75),holes=[(.25,.22,.9,.3),(.7,.22,.9,.3),(.5,.22,.25,.3)])
    ruinwall(-.76,-.72,-.76,.72,1.3,'plaster',seed=5,keep=(1,.7),holes=[(.5,.22,.3,.3)])
    ruinwall(-.8,.72,.8,.72,1.1,'plaster',seed=8,keep=(.9,.25),holes=[(.2,.22,.3,.3),(.45,.25,0,.55)])
    ruinwall(.76,-.72,.76,.72,1.0,'plaster',seed=11,keep=(.85,.15))
    o=box(-.3,-.2,.0,.9,.9,.04,'rooftile');o.rotation_euler=(.62,0,.1);o.location.z=.45      # eingestürzte Dachfläche lehnt an der Nordwand
    pipe([(-.7,-.6,1.2),(.2,.3,.1)],.03,'soot');pipe([(-.7,.1,1.0),(.3,.5,.12)],.03,'soot');pipe([(.7,-.5,.85),(.1,-.1,.15)],.03,'soot')
    box(.55,-.55,0,.22,.22,1.3,'brick');rubble(.5,.45,.5,24,'plaster',7);rubble(.9,.1,.3,10,'brick',9);rubble(-.1,.95,.3,10,'rooftile',4,.06)
    roughall(.022)
@bld
def civ2():   # Lagerhallen-Ruine 3x2
    base(3,2,'conc2',.03)
    ruinwall(-1.3,-.8,1.3,-.8,.85,'olive',seed=21,keep=(1,.8))
    ruinwall(-1.27,-.8,-1.27,.8,.85,'olive',seed=22,keep=(1,.9))
    ruinwall(-1.3,.8,1.3,.8,.85,'olive',seed=23,keep=(.9,.2),holes=[(.35,.7,0,.6)])
    ruinwall(1.27,-.8,1.27,.8,.8,'olive',seed=24,keep=(.85,.1))
    pipe([(-1.0,-.78,.8),(-1.0,.78,.78)],.03,'rust')                                  # ein Träger liegt noch auf beiden Wänden (Westseite steht)
    pipe([(-.4,-.78,.78),(-.2,.5,.05)],.03,'rust');pipe([(.2,-.78,.7),(.45,.4,.04)],.03,'rust');pipe([(.8,-.78,.62),(.9,.2,.05)],.03,'rust')   # eingestürzte Träger
    o=box(-.6,-.1,0,.9,1.0,.03,'rust',bev=0);o.rotation_euler=(-.55,0,.1);o.location.z=.32          # Dachblech lehnt an der Nordwand
    o=box(.5,.3,.03,.9,.8,.03,'rust',bev=0);o.rotation_euler=(.12,-.1,.3)                              # Dachblech liegt am Boden
    box(0,0,0,2.4,1.5,.02,'soot',bev=0);rubble(.7,.4,.7,26,'conc',11);rubble(-.5,.5,.4,10,'rust',3,.08);box(-1.0,.95,0,.3,.3,.3,'wood')
    roughall(.022)
@bld
def pow():    # Kraftwerk 2x2: gepanzerter Reaktorblock mit Kühltürmen und Lamellen
    prism(0,0,0,1.9,1.9,.06,(.03,.03,.03,.03),'conc2',.01)
    prism(-.3,.25,.06,1.1,1.1,.5,(.18,.18,.18,.22),'armor')
    prism(-.3,.25,.56,.6,.55,.14,(.06,.06,.06,.08),'armorT');louver(-.3,.62,.2,'s',.3,.16);louver(.13,.25,.2,'e',.3,.16)
    buttress(-.75,.8,'s',.38,.2,.07);buttress(.15,.8,'s',.38,.2,.07)
    for y in (-.6,.02):
        cyl(.62,y,.06,.29,.7,'armor',seg=32,r2=.2);cyl(.62,y,.76,.21,.03,'armor2',seg=32);cyl(.62,y,.76,.17,.025,'dark',seg=32,bev=0)
        cyl(.62,y,.06,.3,.08,'hazard',seg=32,bev=0)
    for x in (-.75,-.35):prism(x,-.62,.06,.24,.2,.26,(.03,.03,.03,.03),'armor2');cyl(x-.05,-.62,.32,.018,.12,'white',seg=8,bev=0);cyl(x+.05,-.62,.32,.018,.12,'white',seg=8,bev=0)
    pipes([(.2,.45,.25),(.4,.45,.25),(.4,.02,.25)],2,.03,'rust');hatch(-.55,.75,.06,'s',.2,.22)

@bld
def hq():     # Bauhof 3x3: gepanzerter Hauptbau mit schrägen Flanken, Kommandoaufsatz, Kranarm, Warnfeld
    prism(0,0,0,2.9,2.9,.06,(.04,.04,.04,.04),'conc2',.01)
    prism(-.3,-.25,.06,2.0,1.8,.55,(.22,.22,.22,.26),'armor')
    for x in (-1.05,.45):buttress(x,.65,'s',.45,.28,.09)
    for y in (-.75,.3):buttress(.7,y,'e',.45,.28,.09)
    prism(-.35,-.35,.61,1.15,1.0,.32,(.12,.12,.12,.16),'armorT')
    prism(-.45,-.45,.93,.55,.5,.16,(.08,.08,.08,.1),'armor2');cyl(-.45,-.45,1.09,.012,.5,'steel',seg=6,bev=0);cyl(-.3,-.5,1.09,.008,.32,'steel',seg=6,bev=0);lamp(-.45,-.45,1.6,'red')
    slits(-.35,.15,.72,.8,'s',4);slits(.22,-.35,.72,.7,'e',3)
    hatch(-.3,.42,.06,'s',.5,.3);box(-.3,.47,.06,.62,.06,.012,'hazard',bev=0)
    louver(.5,-.6,.2,'e',.25,.14);louver(-.9,.42,.2,'s',.2,.12)
    vent(-.1,-.7,.93);acunit(.05,-.2,.61)
    prism(.95,-.95,.06,.6,.6,.95,(.08,.08,.08,.08),'armor');prism(.95,-.95,1.01,.48,.48,.18,(.04,.04,.04,.04),'armorT');slits(.95,-.68,.8,.3,'s',2);dome(1.02,-.9,1.19,.08,'steel')
    box(.9,.8,.06,.4,.4,.18,'armor2');cyl(.9,.8,.24,.05,1.0,'hazard',seg=8);box(.55,.8,1.24,1.45,.07,.07,'armor2');box(1.2,.8,1.18,.24,.15,.18,'metal');pipe([(-.1,.8,1.24),(-.1,.8,.6)],.008,'dark');box(-.1,.8,.53,.12,.12,.07,'metal')
    box(-.6,1.05,.06,1.4,.5,.01,'hazard',bev=0)
    for (x,y,m) in ((-1.05,1.05,'olive'),(-.7,1.1,'rust'),(-1.05,.8,'armor2')):box(x,y,.07,.26,.2,.22,m,bev=.008)

@bld
def mast():   # Schweigeturm 2x2: Gittermast mit Sendern
    base(2,2);box(0,0,.06,.8,.8,.3,'conc')
    for sx,sy in ((-1,-1),(1,-1),(1,1),(-1,1)):pipe([(sx*.32,sy*.32,.36),(sx*.08,sy*.08,2.6)],.03,'steel')
    for z in (.9,1.4,1.9,2.3):
        r=.32-(z-.36)*.107;pipe([(-r,-r,z),(r,-r,z),(r,r,z),(-r,r,z),(-r,-r,z)],.018,'steel')
    cyl(0,0,2.6,.03,.6,'red',bev=0);dome(.25,.2,1.6,.16,'white');dome(-.2,.25,2.0,.12,'white');box(.6,.6,.06,.4,.4,.35,'metal');box(.6,.6,.41,.3,.3,.04,'team')
@bld
def ref():    # Raffinerie 3x2: Aufbereitungshalle, drei Silos mit Ringen, Andockplatte
    box(0,0,0,2.9,1.9,.05,'conc2',bev=.01)
    t=block(-.55,-.25,.05,1.5,1.1,.6,'corr',seed=21,wins=1)
    box(-.55,-.25,t+.012,.9,.5,.18,'team',bev=.01);vent(-1.0,-.55,t+.012)
    door(-.55,.3,'s',.6,.42,'metal');box(-.55,.315,.48,.7,.04,.04,'warn',bev=0)
    for x,y in ((.75,-.5),(1.15,-.5),(.95,-.1)):
        cyl(x,y,.05,.19,1.0,'steel',seg=32);dome(x,y,1.05,.19,'steel',.45)
        for z in (.25,.55,.85):cyl(x,y,z,.198,.02,'metal',seg=32,bev=0)
        ladder(x,y+.19,.05,1.05,'s')
    pipes([(.75,-.5,.6),(.35,-.5,.6),(.35,-.25,.6),(.2,-.25,.6)],2,.035,'rust');pipe([(.95,-.1,.3),(.95,.35,.3),(.6,.35,.3)],.04,'rust')
    box(.25,.6,.05,2.0,.5,.02,'conc2',bev=0);box(.25,.6,.07,1.8,.36,.008,'dark',bev=0)
    for x in (-.7,1.2):box(x,.6,.07,.06,.4,.01,'warn',bev=0)
    cyl(-1.1,.6,.05,.08,.85,'metal',seg=12);cyl(-1.1,.6,.9,.1,.04,'warn',seg=12);lamp(-1.1,.6,.97,'red')

@bld
def bar():    # Kaserne 2x2: zwei Mannschaftsbunker mit Schrägdach, Verbindungsgang, Scharten
    prism(0,0,0,1.9,1.9,.06,(.03,.03,.03,.03),'conc2',.01)
    for x in (-.45,.45):
        prism(x,-.1,.06,.75,1.35,.42,(.18,.18,.08,.12),'armor');prism(x,-.1,.48,.35,1.1,.08,(.04,.04,.04,.04),'armorT')
        slits(x,.53,.25,.4,'s',3);hatch(x,.55,.06,'s',.18,.2)
    box(0,-.2,.06,.3,.45,.26,'armor2');louver(0,.03,.12,'s',.2,.1)
    buttress(.83,-.4,'e',.3,.18,.07);buttress(.83,.2,'e',.3,.18,.07)
    cyl(.75,.75,.06,.015,.9,'steel',seg=6,bev=0);box(.84,.75,.8,.18,.01,.12,'armorT',bev=0)
    for i in range(6):box(-.7+i*.13,.82,.06,.12,.08,.07,'sand',bev=.02)

@bld
def fac():    # Fahrzeugwerk 3x2: Montagehalle mit großem Tor nach Süden
    base(3,2);box(-.2,-.2,.06,2.2,1.3,.85,'conc');box(-.2,-.2,.91,2.28,1.38,.08,'team');box(-.2,.455,.1,1.1,.04,.6,'dark',bev=0);box(-.2,.47,.7,1.2,.06,.07,'warn')
    for x in (-.9,-.3,.3):box(x,-.2,.99,.35,.9,.14,'steel')
    box(1.15,-.4,.06,.5,.8,1.05,'conc');box(1.15,-.4,1.11,.56,.86,.06,'team');windows(1.15,-.4,.5,.8,.75,2,'glass',w=.16,hh=.12)
    cyl(1.1,.5,.06,.09,1.2,'metal');cyl(1.1,.5,1.26,.11,.05,'warn');cyl(.8,.6,.06,.07,.9,'metal');box(-.2,.8,.06,1.3,.3,.02,'warn');box(-1.2,.7,.06,.3,.3,.25,'rust')
@bld
def rad():    # Radar 2x2: Betriebsgebäude und große Schüssel
    base(2,2);box(-.2,-.1,.06,1.1,1.1,.5,'conc');box(-.2,-.1,.56,1.16,1.16,.06,'team');windows(-.2,-.1,1.1,1.1,.28,2,'glass',w=.2,hh=.1)
    cyl(.1,-.1,.62,.09,.5,'steel');o=dome(.1,-.1,1.25,.5,'white',.35);o.rotation_euler=(math.radians(200),math.radians(-25),0);cyl(.1,-.1,1.1,.03,.35,'dark',bev=0)
    box(.65,.6,.06,.35,.35,.5,'metal');cyl(.65,.6,.56,.02,.7,'steel',bev=0);box(-.7,.7,.06,.3,.2,.2,'olive')
@bld
def rep():    # Werkstatt 2x2: Wartungsplatte mit Greifarmen
    base(2,2,'conc2',.08);box(0,0,.08,1.3,1.3,.03,'warn');box(0,0,.11,1.14,1.14,.01,'dark',bev=0);box(0,0,.12,.5,.12,.005,'white',bev=0);box(0,0,.12,.12,.5,.005,'white',bev=0)
    for sx,sy in ((-1,-1),(1,-1),(-1,1),(1,1)):
        box(sx*.78,sy*.78,.08,.24,.24,.3,'metal');pipe([(sx*.78,sy*.78,.38),(sx*.62,sy*.62,.75),(sx*.4,sy*.4,.6)],.035,'team');box(sx*.4,sy*.4,.56,.08,.08,.08,'steel')
@bld
def tec():    # Technikum 2x2: Labor mit leuchtender Kuppel
    base(2,2);box(0,0,.06,1.5,1.5,.45,'white');box(0,0,.51,1.56,1.56,.06,'team');dome(0,0,.57,.5,'glass',.8);cyl(0,0,.57,.56,.06,'steel',seg=24)
    windows(0,0,1.5,1.5,.25,3,'glass',w=.2,hh=.1);box(0,.76,.1,.26,.03,.3,'dark',bev=0)
    for sx in (-1,1):cyl(sx*.82,.82,.06,.06,.7,'steel');dome(sx*.82,.82,.76,.07,'plasma')
@bld
def mg():     # Bunker 1x1
    cyl(0,0,0,.46,.1,'conc2',seg=8);cyl(0,0,.1,.4,.26,'conc',seg=8);cyl(0,0,.36,.34,.06,'conc2',seg=8);box(.12,.3,.2,.3,.2,.06,'dark',bev=0);box(.33,.08,.2,.18,.3,.06,'dark',bev=0);sandbags(0,0,.47,8,10,170,rows=1)
@bld
def tur():socket(.36,.24)
@bld
def sam():socket(.38,.2);box(0,0,.2,.5,.5,.05,'metal')
@bld
def rkt():socket(.38,.2);box(0,0,.2,.46,.46,.05,'warn')
@bld
def gat():socket(.38,.2);cyl(0,0,.2,.3,.05,'metal')
@bld
def how():cyl(0,0,0,.47,.06,'conc2',seg=10);sandbags(0,0,.42,10,rows=2);cyl(0,0,.06,.25,.06,'metal')
@bld
def cbat():   # Fernbatterie 2x2: schwerer Geschützsockel
    base(2,2);cyl(0,0,.06,.72,.3,'conc',seg=12);cyl(0,0,.36,.55,.08,'team',seg=12)
    for sx,sy in ((-1,-1),(1,-1),(-1,1),(1,1)):box(sx*.74,sy*.74,.06,.26,.26,.24,'metal')
    box(-.75,0,.06,.2,.5,.3,'olive')
@bld
def mort():cyl(0,0,0,.47,.06,'conc2',seg=10);sandbags(0,0,.4,9,rows=2);o=cyl(0,0,.06,.07,.5,'metal');o.rotation_euler=(.5,0,-.8);box(.1,.12,.06,.16,.16,.1,'olive')
@bld
def flamt():cyl(0,0,0,.44,.08,'conc2',seg=8);cyl(0,0,.08,.3,.5,'metal',r2=.22);cyl(0,0,.58,.26,.1,'warn');cyl(.18,.18,.2,.12,.34,'rust');cyl(-.1,.24,.2,.1,.3,'rust');o=cyl(.12,.12,.64,.06,.34,'dark');o.rotation_euler=(math.radians(70),0,math.radians(-135));dome(0,0,.68,.08,'fire')
@bld
def laser():cyl(0,0,0,.42,.08,'conc2',seg=8);cyl(0,0,.08,.26,.3,'metal',r2=.16);cyl(0,0,.38,.1,1.1,'steel');[cyl(0,0,z,.17,.05,'team') for z in (.6,.9,1.2)];dome(0,0,1.48,.15,'red')
@bld
def plas():cyl(0,0,0,.44,.08,'conc2',seg=8);cyl(0,0,.08,.32,.34,'metal',r2=.2);[pipe([(math.cos(a)*.2,math.sin(a)*.2,.42),(math.cos(a)*.26,math.sin(a)*.26,.9),(math.cos(a)*.12,math.sin(a)*.12,1.15)],.03,'steel') for a in (0,2.09,4.19)];dome(0,0,.86,.17,'plasma',1);cyl(0,0,.42,.12,.4,'team')
@bld
def gap():cyl(0,0,0,.44,.08,'conc2',seg=8);box(0,0,.08,.5,.5,.3,'metal');cyl(0,0,.38,.08,.5,'steel');o=dome(0,0,.95,.3,'team',.4);o.rotation_euler=(math.pi,0,0);dome(0,0,.9,.1,'glass')
@bld
def gen():    # Schildgenerator 2x2
    base(2,2);cyl(0,0,.06,.7,.3,'conc',seg=12);cyl(0,0,.36,.5,.3,'metal',seg=12,r2=.35);dome(0,0,.66,.38,'glass',1);cyl(0,0,.66,.42,.05,'team',seg=24)
    for a in range(4):
        x,y=math.cos(a*1.571+.785)*.78,math.sin(a*1.571+.785)*.78;cyl(x,y,.06,.08,.8,'steel');dome(x,y,.86,.09,'plasma');pipe([(x,y,.5),(x*.6,y*.6,.5)],.03,'team')
@bld
def sw():     # Orbitalkanone 2x2
    base(2,2);cyl(0,0,.06,.75,.35,'conc',seg=12);cyl(0,0,.41,.6,.1,'team',seg=12);box(0,0,.51,.7,.7,.4,'metal')
    o=cyl(.12,.12,1.2,.2,1.5,'steel',r2=.13);o.rotation_euler=(math.radians(28),0,math.radians(-135));o=cyl(.02,.02,.95,.26,.5,'team');o.rotation_euler=(math.radians(28),0,math.radians(-135))
    dome(-.25,-.25,.91,.16,'plasma');box(-.75,.7,.06,.3,.3,.4,'metal');box(.75,-.7,.06,.3,.3,.4,'metal');pipe([(-.75,.7,.3),(-.4,.4,.3)],.04,'warn')
@bld
def yard():   # Werft 3x3: Pier, Helling, Kran
    box(0,-.9,0,2.8,.9,.16,'conc2');box(-1.05,.3,0,.5,1.9,.16,'conc2');box(1.05,.3,0,.5,1.9,.16,'conc2')
    box(-.5,-1.0,.16,1.3,.6,.55,'conc');box(-.5,-1.0,.71,1.36,.66,.06,'team');windows(-.5,-1.0,1.3,.6,.4,3,'glass',w=.2,hh=.1,sides='s')
    box(-1.05,.3,.16,.12,1.7,.9,'warn');box(1.05,.3,.16,.12,1.7,.9,'warn');box(0,.3,1.06,2.3,.16,.12,'warn');box(.2,.3,.96,.3,.26,.14,'metal');pipe([(.2,.3,.96),(.2,.3,.45)],.012,'dark')
    box(.9,-1.0,.16,.4,.4,.5,'metal');cyl(.9,-1.0,.66,.02,.6,'steel',bev=0)
    for y in (-.3,.3,.9):box(0,y,.02,1.5,.08,.06,'rust',bev=0)
@bld
def rig():    # Bohrinsel 2x2
    for sx,sy in ((-1,-1),(1,-1),(-1,1),(1,1)):cyl(sx*.65,sy*.65,0,.09,.5,'steel')
    box(0,0,.45,1.7,1.7,.12,'conc2');box(-.3,-.3,.57,.8,.8,.4,'conc');box(-.3,-.3,.97,.86,.86,.05,'team')
    for sx,sy in ((-1,-1),(1,-1),(1,1),(-1,1)):pipe([(.35+sx*.22,.35+sy*.22,.57),(.35+sx*.05,.35+sy*.05,1.9)],.025,'steel')
    for z in (1.0,1.45):
        r=.22-(z-.57)*.128;pipe([(.35-r,.35-r,z),(.35+r,.35-r,z),(.35+r,.35+r,z),(.35-r,.35+r,z),(.35-r,.35-r,z)],.016,'steel')
    cyl(-.55,.5,.57,.14,.3,'rust');o=pipe([(.6,-.6,.6),(1.1,-1.1,1.0)],.02,'steel');dome(1.1,-1.1,1.0,.05,'fire')
@bld
def hosp():   # Feldlazarett 2x2
    base(2,2);box(-.1,-.1,.06,1.4,1.2,.5,'white');gable(-.1,-.1,.56,1.4,1.2,.3,'white',along='x');box(-.1,.51,.1,.3,.03,.34,'dark',bev=0)
    box(-.1,.1,.75,.34,.03,.1,'red',bev=0);o=box(-.1,.36,.67,.3,.01,.09,'red',bev=0);box(-.1,.28,.72,.09,.01,.3,'red',bev=0)
    box(.75,.6,.06,.34,.5,.26,'olive');box(.75,.6,.32,.3,.3,.01,'white',bev=0);box(.75,.6,.33,.2,.06,.005,'red',bev=0);box(.75,.6,.33,.06,.2,.005,'red',bev=0);windows(-.1,-.1,1.4,1.2,.3,3,'glass',w=.14,hh=.1,sides='e')
@bld
def mshop():  # Maschinenwerkstatt 2x2
    base(2,2);box(-.15,-.15,.06,1.3,1.3,.6,'brick');gable(-.15,-.15,.66,1.3,1.3,.28,'rust',along='y');box(-.15,.51,.1,.6,.03,.42,'dark',bev=0)
    cyl(.5,-.6,.06,.08,1.1,'brick');cyl(.5,-.6,1.16,.1,.05,'dark');box(.7,.55,.06,.36,.4,.24,'metal');cyl(.7,.55,.3,.14,.06,'steel',seg=8);cyl(-.75,.7,.06,.12,.26,'rust');cyl(-.5,.78,.06,.12,.26,'olive')
@bld
def oil():    # Ölbohrturm 2x2
    base(2,2,'conc2',.04)
    for sx,sy in ((-1,-1),(1,-1),(1,1),(-1,1)):pipe([(-.2+sx*.36,-.1+sy*.36,.04),(-.2+sx*.07,-.1+sy*.07,1.9)],.03,'steel')
    for z in (.5,1.0,1.45):
        r=.36-(z-.04)*.156;pipe([(-.2-r,-.1-r,z),(-.2+r,-.1-r,z),(-.2+r,-.1+r,z),(-.2-r,-.1+r,z),(-.2-r,-.1-r,z)],.018,'steel')
    box(-.2,-.1,1.9,.2,.2,.1,'warn');cyl(-.2,-.1,.04,.05,1.86,'dark',bev=0);cyl(.6,.5,.04,.26,.5,'rust');cyl(.6,.5,.54,.27,.04,'team');box(.55,-.6,.04,.4,.3,.3,'metal');pipe([(.6,.3,.25),(.1,.1,.25),(-.2,-.1,.25)],.04,'rust')
@bld
def air():    # Flugfeld 3x2
    base(3,2,'conc2',.05);box(-.35,0,.05,2.0,1.6,.02,'dark');cyl(-.35,0,.07,.55,.008,'white',seg=32,bev=0);cyl(-.35,0,.078,.47,.006,'dark',seg=32,bev=0);box(-.35,0,.085,.1,.5,.004,'white',bev=0);box(-.5,0,.085,.08,.5,.004,'white',bev=0);box(-.2,0,.085,.08,.5,.004,'white',bev=0);box(-.35,0,.086,.3,.08,.004,'white',bev=0)
    box(1.1,-.45,.05,.5,.6,.9,'conc');box(1.1,-.45,.95,.62,.72,.22,'glass');box(1.1,-.45,1.17,.66,.76,.05,'team');cyl(1.1,-.45,1.22,.02,.5,'steel',bev=0)
    for x,y in ((-1.3,-.75),(.6,-.75),(-1.3,.75),(.6,.75)):cyl(x,y,.05,.03,.12,'metal');dome(x,y,.17,.04,'green')
    box(1.1,.5,.05,.4,.4,.3,'olive')
@bld
def wall():box(0,0,0,1.0,1.0,.12,'conc2',bev=.02);box(0,0,.12,.86,.86,.42,'conc',bev=.04);box(0,0,.54,.9,.9,.06,'conc2',bev=.02)
@bld
def sand():
    for k in range(3):
        n=4-k
        for i in range(n):
            for j in range(n):box((i-(n-1)/2)*.24,(j-(n-1)/2)*.24,k*.1,.25,.23,.1,'sand',rot=(i+j+k)%2*90,bev=.04)
def gate(L,hz,opn):
    for s in (-1,1):
        x,y=(s*(L/2-.25),0) if hz else (0,s*(L/2-.25));box(x,y,0,.46,.46,.75,'conc');box(x,y,.75,.52,.52,.08,'team');dome(x,y,.83,.06,'green' if opn else 'red')
    if not opn:
        if hz:box(0,0,.05,L-.9,.16,.5,'metal');box(0,0,.25,L-.9,.18,.08,'warn')
        else:box(0,0,.05,.16,L-.9,.5,'metal');box(0,0,.25,.18,L-.9,.08,'warn')
    else:
        if hz:box(0,0,0,L-.9,.3,.03,'dark',bev=0)
        else:box(0,0,0,.3,L-.9,.03,'dark',bev=0)
for nm,L,hz in (('gate',3,1),('gatev',3,0),('gate2',5,1),('gate2v',5,0)):
    B[nm]=(lambda L=L,hz=hz:gate(L,hz,0));B[nm+'_o']=(lambda L=L,hz=hz:gate(L,hz,1))
def tport(dx,dy):   # Tunnelportal 1x1, Öffnung in Richtung (dx,dy)
    r=0 if dy else 90;box(0,0,0,1.0,1.0,.75,'conc',bev=.05);box(0,0,.75,1.06,1.06,.1,'conc2');box(dx*.46,dy*.46,0,.6 if dy else .12,.12 if dy else .6,.55,'dark',bev=0)
    box(dx*.5,dy*.5,.56,.74 if dy else .1,.1 if dy else .74,.08,'warn');box(-dx*.3,-dy*.3,.85,.5,.5,.15,'stone')
    for s in (-1,1):box(dx*.52+(s*.36 if dy else 0),dy*.52+(0 if dy else s*.36),0,.1,.1,.6,'warn')
for nm,d in (('tport_s',(0,1)),('tport_n',(0,-1)),('tport_e',(1,0)),('tport_w',(-1,0))):B[nm]=(lambda d=d:tport(*d))
def base(w,h,m='conc2',z=.06):box(0,0,0,w-.14,h-.14,z,m)
def sandbags(cx,cy,r,n=10,a0=0,a1=360,z=0,rows=2):
    for k in range(rows):
        for i in range(n):
            a=math.radians(a0+(a1-a0)*(i+.5*(k%2))/n);o=box(cx+math.cos(a)*r,cy+math.sin(a)*r,z+k*.085,.2,.11,.085,'sand',rot=math.degrees(a)+90,bev=.03)
def socket(r=.36,h=.22,m='conc'):   # runder Sockel für drehbare Waffen (Turm wird im Spiel darübergezeichnet)
    cyl(0,0,0,r+.06,.08,'conc2',seg=10);cyl(0,0,.08,r,h-.08,m,seg=10);cyl(0,0,h,r*.72,.04,'team')
if __name__=='__main__':
    a=sys.argv[sys.argv.index('--')+1:];out=a[0];names=a[1:] or list(B);mf=os.path.join(out,'meta.json');meta=json.load(open(mf)) if os.path.exists(mf) else {}
    for n in names:
        reset();B[n]()
        if not n.startswith('civ'):
            roughall(.006)      # leichte Abnutzung: keine messerscharfen Kanten
            if n not in('wall','sand','slab') and not n.startswith(('gate','tport')):imperfect(hash(n)%997)
            if DAMAGE>0:
                import iso_lib;fp=[o for o in bpy.context.scene.objects if o.type=='MESH' and not o.is_shadow_catcher];bx=max((abs(v) for o in fp for v in (o.location.x,o.location.y)),default=.5)
                wreck(bx*2,bx*2,hash(n)%97)
        render('iso_'+n+('_d' if DAMAGE>0 else ''),out,meta)
    json.dump(meta,open(mf,'w'),indent=0)
