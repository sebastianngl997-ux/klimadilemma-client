# Flotte (Wasserlinie z=0): geschwungene Rümpfe aus Spantenflächen, Decksausrüstung, Reling, Gittermasten, Gischt an der Wasserlinie.
# Überschreibt die einfachen Schiffe aus units.py. Turmdrehpunkte (piv) und Deckshöhen der Träger bleiben gleich, das Spiel rechnet damit.
from kit import *
import kit,random
from units import V,STY,ring
kit.DEF.update({
 'rumpf':dict(fuge=(.74,.74,.73),col=(.225,.255,.28),rough=.5,seam=.62,wear=.18,edge=(.42,.44,.45),var=.06,dust=0,grime=.45,run=.5,fleck=.5,oil=.05,chip=(.16,.07,.04)),
 'aufb':dict(fuge=(.76,.76,.75),col=(.36,.398,.425),rough=.5,seam=.42,wear=.15,edge=(.6,.62,.62),var=.05,dust=0,grime=.62,run=.35,fleck=.42,oil=.0,chip=(.2,.1,.06)),
 'dach':dict(col=(.15,.165,.172),rough=.8,wear=.15,edge=(.35,.36,.36),var=.12,dust=0,grime=.6,fleck=.35,oil=.1),
 'belag':dict(col=(.082,.094,.1),rough=.9,seam=.8,wear=.12,edge=(.24,.25,.25),var=.18,dust=0,grime=.65,run=.12,fleck=.4,oil=.25),
 'teak':dict(col=(.235,.155,.085),rough=.8,wear=.1,edge=(.36,.27,.17),var=.16,dust=0,grime=.65,fleck=.4,oil=.15),
 'boot':dict(col=(.018,.018,.02),rough=.45,wear=.25,edge=(.14,.12,.1),dust=0,run=.5,fleck=.3),
 'mund':dict(col=(.17,.18,.185),rough=.4,metal=.35,wear=.35,edge=(.42,.42,.42),dust=0,fleck=.3),
 'reling':dict(col=(.46,.48,.48),rough=.5,wear=0,dust=0,grime=.2,fleck=.1,oil=0),
 'rostf':dict(col=(.17,.075,.035),rough=.9,wear=0,dust=0,fleck=.6,oil=0),
 'teams':dict(col=(.006,.045,.46),rough=.5,wear=.25,edge=(.12,.24,.6),dust=0,grime=.35,var=.06,fleck=.35,oil=0,chip=(.02,.05,.2)),
 'ziffer':dict(col=(.85,.87,.87),rough=.6,wear=.15,edge=(.5,.5,.5),dust=0,grime=.2,fleck=.3,oil=0),
 'spur':dict(col=(.03,.032,.034),rough=.95,wear=.1,edge=(.1,.1,.1),dust=0,fleck=.7,oil=0),
 'schlauch':dict(col=(.42,.12,.02),rough=.7,wear=.1,edge=(.6,.3,.1),dust=0,grime=.7),
 'schwarz':dict(fuge=(.66,.66,.66),col=(.05,.058,.066),rough=.6,seam=.5,wear=.12,edge=(.16,.17,.18),var=.15,dust=0,grime=.6,run=.12,fleck=.45,oil=.1),
})
def gischt(k,al):
    """weißer, zerrissener Schaumrand"""
    if k in kit.MATS:return
    m=bpy.data.materials.new(k);m.use_nodes=True;nt=m.node_tree;L=nt.links;b=nt.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(.8,.87,.9,1);b.inputs['Roughness'].default_value=.8
    tc=nt.nodes.new('ShaderNodeTexCoord');n=nt.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=26;n.inputs['Detail'].default_value=7;n.inputs['Roughness'].default_value=.68;L.new(tc.outputs['Object'],n.inputs['Vector'])
    r=nt.nodes.new('ShaderNodeMapRange');r.inputs[1].default_value=.4;r.inputs[2].default_value=.62;r.inputs[3].default_value=al*.18;r.inputs[4].default_value=al;L.new(n.outputs['Fac'],r.inputs[0]);L.new(r.outputs[0],b.inputs['Alpha']);kit.MATS[k]=m
def schaum(C,w=.016):
    """Schaumrand entlang der geschlossenen Wasserlinie C (gegen den Uhrzeigersinn)"""
    for k,(al,q) in enumerate(((.85,1),(.5,1.6),(.22,2.4))):gischt('gischt%d'%k,al)
    n=len(C);N=[]
    for i in range(n):
        a,b=C[i-1],C[(i+1)%n];dx,dy=b[0]-a[0],b[1]-a[1];l=math.hypot(dx,dy) or 1;N.append((dy/l,-dx/l))
    o=-.006
    for k,q in enumerate((1,1.4,2.0)):
        p=o+w*q;v=[(c[0]+m[0]*d,c[1]+m[1]*d,.002-k*.0006) for d in(o,p) for c,m in zip(C,N)];f=[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)];mesh(v,f,'gischt%d'%k,0);o=p
class Rumpf:
    """u: 0 Heck … 1 Bug, v: 0 Wasserlinie … 1 Deckskante"""
    def __init__(s,L,W,h,bug=1.7,rake=.13,heck=.8,u0=.42,deck='belag',pd=2.7,pw=1.5,m='rumpf',boot=.016,stufe=None,foam=.016):
        s.L,s.W,s.h,s.bug,s.rake,s.heck,s.u0,s.pd,s.pw,s.stufe=L,W,h,bug,rake,heck,u0,pd,pw,stufe
        nu,vs=44,[0,.18,.36,.54,.72,.87,1];U=[i/nu for i in range(nu+1)]
        if stufe:U=sorted(set(U+[stufe[0]-.001,stufe[0]+.001]))
        def flaeche(Z,mat):
            for sd in(1,-1):
                g=[[Z(u,j) for u in U] for j in range(2 if mat=='boot' else len(vs))];v=[(p[0],p[1]*sd,p[2]) for r in g for p in r];n=len(U)
                f=[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(len(g)-1) for i in range(n-1)];o=mesh(v,f if sd==1 else [q[::-1] for q in f],mat,0,smooth=True)
        flaeche(lambda u,j:s.S(u,vs[j]) if j else (*s.S(u,0)[:2],boot*.9),m)
        flaeche(lambda u,j:(s.S(u,0)[0],s.S(u,0)[1]*(1.003 if j else .97),boot if j else -.03),'boot')
        for sd,(z0,z1,mm) in((1,(-.03,boot,'boot')),(1,(boot,None,m))):   # Spiegelheck
            a=[s.S(0,q) for q in(vs if z1 is None else (0,0))];
            if z1 is not None:a=[(a[0][0],a[0][1]*.97,z0),(a[0][0],a[0][1],z1)]
            else:a[0]=(a[0][0],a[0][1],boot)
            mesh([(p[0],q*p[1],p[2]) for p in a for q in(1,-1)],[(i*2,i*2+1,i*2+3,i*2+2) for i in range(len(a)-1)],mm,0)
        D=[s.S(u,1) for u in U];k=len(D);mesh([(x,q*max(.001,y-.007),z-.006) for q in(1,-1) for x,y,z in D],[(i,i+1,k+i+1,k+i) for i in range(k-1)],deck,0)
        # Schanzkleidkante
        for q in(1,-1):tube([(x,q*max(0,y-.002),z) for x,y,z in D],.0032,'aufb',1)
        if foam:
            w=[s.S(u,0)[:2] for u in U];schaum(w and [(x,-y) for x,y in w]+[(x,y) for x,y in reversed(w)],foam)
    def zd(s,u):
        z=s.h*(1+(s.bug-1)*max(0,(u-.4)/.6)**1.7+.05*max(0,(.25-u)/.25)**2)
        return z-s.stufe[1] if s.stufe and u<s.stufe[0] else z
    def S(s,u,v):
        a=s.L/2;x0=-a+(1-v)*.012;x1=a-s.rake*(1-v)**1.15;x=x0+u*(x1-x0);p=s.pw+(s.pd-s.pw)*v**1.3
        f=1-max(0,(u-s.u0)/(1-s.u0))**p if u>s.u0 else s.heck+(1-s.heck)*math.sin(min(1,u/.36)*math.pi/2)
        return x,max(.0015,s.W/2*f*(.88+.12*v**.7)),.0+s.zd(u)*v
    def u(s,x):return min(1,max(0,(x+s.L/2)/s.L))
    def z(s,x):return s.zd(s.u(x))-.006
    def y(s,x):return s.S(s.u(x),1)[1]
    def patch(s,u0,u1,v0,v1,m,sl=0,off=.0022,sides=(1,-1),n=6):
        for sd in sides:
            g=[]
            for v in(v0,(v0+v1)/2,v1):
                for i in range(n+1):x,y,z=s.S(u0+(u1-u0)*i/n+sl*(v-v0),v);g.append((x,sd*(y+off),z))
            mesh(g,[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in(0,1) for i in range(n)],m,0)
    def nummer(s,txt,u,h=.4,v=.42):
        """Rumpfnummer aus Balken, auf beiden Seiten lesbar"""
        SEG={'0':'abcdef','1':'bc','2':'abged','3':'abgcd','4':'fgbc','5':'afgcd','6':'afgedc','7':'abc','8':'abcdefg','9':'abfgcd'};w=h*s.h/s.L*.75;t=w*.26
        for sd in(1,-1):
            for k,c in enumerate(txt):
                q=k if sd==-1 else len(txt)-1-k;u0=u+q*w*1.35;R=lambda a,b,c_,d:s.patch(a,b,c_,d,'ziffer',off=.003,sides=(sd,),n=1);li,re=(u0,u0+w) if sd==-1 else (u0+w,u0);th=.066*h/.4
                for g in SEG[c]:
                    if g in'agd':vv={'a':v+h-th,'g':v+h/2-th/2,'d':v}[g];R(u0,u0+w,vv,vv+th)
                    else:
                        e=li if g in'fe' else re;d=t if e==u0 else -t;lo=v+h/2 if g in'fb' else v;R(min(e,e+d),max(e,e+d),lo,lo+h/2)
    def reling(s,u0=.0,u1=.97,st=.042,h=.026,lu=()):
        for sd in(1,-1):
            n=max(2,int((u1-u0)*s.L/st));P=[]
            for i in range(n+1):
                x,y,z=s.S(u0+(u1-u0)*i/n,1);p=(x,sd*max(.002,y-.006),z);P.append(p);cyl(*p,.0016,h,'z','reling',4,bev=0)
            for q in(.5,1):tube([(x,y,z+h*q) for x,y,z in P],.0013,'reling',0)
    def kram(s,seed,frei=(),n=26,u0=.03,u1=.93):
        """Lüfter, Kisten, Poller, Luken, Schlauchkästen am Decksrand (frei = belegte x-Bereiche)"""
        r=random.Random(seed)
        for i in range(n):
            u=u0+(u1-u0)*(i+r.random()*.7)/n;x,y,z=s.S(u,1);z-=.006;sd=1 if i%2 else -1;q=r.random()
            if y<.035:continue
            Y=sd*(y-.02)
            if q<.3:[cyl(x+d,Y,z,.0055,.017,'z','boot',8,bev=0) for d in(-.009,.009)]
            elif q<.5:cyl(x,Y,z,.007,.024,'z','aufb',8,bev=0);ball(x,Y,z+.026,.011,'aufb',seg=8)
            elif q<.7:box(x,Y,z,.034,.02,.02,'dach',.002)
            elif q<.82:box(x,Y,z,.022,.016,.03,'schlauch',.002)
            elif not any(a<x<b for a,b in frei):box(x,sd*y*.5,z,.045,.04,.009,'dach',.003);box(x,sd*y*.5,z+.009,.036,.031,.003,'aufb',.001)
        # Vordeck: Ankerwinde, Ketten, Klüsen, Anker mit Rostfahne
        a=s.L/2;x=a*.73;z=s.z(x);[cyl(x,q*.018,z,.011,.02,'z','mund',12) for q in(-1,1)];both(lambda q:tube([(x,q*.018,z+.006),(x+a*.13,q*.012,s.z(x+a*.13)+.005)],.0032,'boot',1));box(x-.035,0,z,.024,.05,.016,'dach',.003)
        s.patch(.905,.925,.5,.78,'boot',off=.004);s.patch(.9,.93,.52,.6,'boot',off=.005);s.patch(.907,.919,.06,.5,'rostf',off=.0015)
        for u in(.13,.31,.47,.62,.77):s.patch(u,u+.0045,.12,.86,'rostf',off=.0012,n=1)
        for i in range(int(s.L/.07)):
            u=.1+.72*i/int(s.L/.07);X,Y,Z=s.S(u,.7);both(lambda q:cyl(X,q*Y,Z,.0052,.006,'y','spur',8,cx=True,bev=0))
        cyl(-a+.02,0,s.z(-a),.002,.07,'z','reling',5,bev=0);box(-a-.002,0,s.z(-a)+.045,.04,.002,.024,'teams',0)
def haus(x,z,sx,sy,h,win=1,m='aufb',nei=.022,dach=True,rel=False,tuer=True,y=0,f=.94):
    """Aufbaublock mit geneigten Wänden, Fensterreihe, Schotten und abgesetztem Dach"""
    c=min(.045,sy*.28,sx*.4);B=[(sx/2,sy/2-c),(sx/2-c,sy/2),(-sx/2,sy/2)];T=[(sx/2-nei,(sy/2-c)*f),(sx/2-c-nei*.6,sy/2*f),(-sx/2+nei*.3,sy/2*f)]
    def g():
        plan(B,0,h,m,top=T,bev=.003);at=lambda i,t:(B[i][0]+(T[i][0]-B[i][0])*t,B[i][1]+(T[i][1]-B[i][1])*t)
        if dach:plan([(a+.004,b+.004) for a,b in T[:2]]+[(T[2][0]-.004,T[2][1]+.004)],h,h+.006,'dach',bev=.0015)
        if win:   # einzelne Scheiben ringsum
            t0=.55;t1=.8;P=[at(0,t0),at(1,t0),at(2,t0)];Q=[at(0,t1),at(1,t1),at(2,t1)];E=[((P[0][0],-P[0][1]),P[0],(Q[0][0],-Q[0][1]),Q[0]),(P[0],P[1],Q[0],Q[1]),(P[1],(P[1][0]+(P[2][0]-P[1][0])*win*.5,P[2][1]),Q[1],(Q[1][0]+(Q[2][0]-Q[1][0])*win*.5,Q[2][1]))]
            for k,(a,b,c_,d) in enumerate(E):
                l=math.hypot(b[0]-a[0],b[1]-a[1]);n=max(1,int(l/.02));nx,ny=(b[1]-a[1])/l,-(b[0]-a[0])/l
                if nx*(a[0]+b[0])+ny*(a[1]+b[1])<0:nx,ny=-nx,-ny
                for i in range(n):
                    e0,e1=(i+.12)/n,(i+.88)/n;w=[(p[0]+(q[0]-p[0])*e+nx*.0018,p[1]+(q[1]-p[1])*e+ny*.0018,H) for p,q,H in((a,b,h*t0),(c_,d,h*t1)) for e in(e0,e1)]
                    for sd in((1,) if k==0 else (1,-1)):mesh([(X,sd*Y,Z) for X,Y,Z in w],[(0,1,3,2)],'glass',0)
        if tuer:both(lambda s:(box(-sx*.28,s*(sy/2*.985),.004,.018,.004,min(.042,h*.6),'dach',.001),cyl(-sx*.02,s*sy/2*.975,h*.42,.005,.006,'y','spur',8,cx=True,bev=0),cyl(-sx*.13,s*sy/2*.975,h*.42,.005,.006,'y','spur',8,cx=True,bev=0)))
        if rel:
            P=[(T[0][0],-T[0][1]),T[0],T[1],T[2]];P=[(T[2][0],-T[2][1]),(T[1][0],-T[1][1])]+P;
            for q in(.5,1):tube([(a,b,h+.006+.022*q) for a,b in P],.0012,'reling',0)
            for a,b in P:cyl(a,b,h+.006,.0016,.022,'z','reling',4,bev=0)
    xf(g,Matrix.Translation((x,y,z)))
def gitter(x,z,h,b=.03,arm=.075,radar=True):
    """Gittermast mit Rahen, Drehradar, Kuppeln und Antennen"""
    e=.28;c=lambda i,t:(x+(1 if i in(0,1) else -1)*b*(1-t*(1-e)),(1 if i in(0,3) else -1)*b*.8*(1-t*(1-e)),z+h*t)
    for i in range(4):tube([c(i,0),c(i,1)],.0034,'mund',1)
    for k in range(5):
        t,q=k/5,(k+1)/5
        for i in range(4):tube([c(i,t),c((i+1)%4,q)],.0018,'mund',0);tube([c(i,q),c((i+1)%4,q)],.0018,'mund',0)
    for t,w in((.55,arm*.8),(.86,arm)):tube([(x,-w,z+h*t),(x,w,z+h*t)],.0028,'mund',1);[box(x,s*w,z+h*t,.007,.007,.016,'aufb',.001) for s in(-1,1)]
    box(x+b*.9,0,z+h*.4,.045,.05,.006,'dach',.001);ball(x+b*1.1,0,z+h*.4+.02,.017,'white',seg=12)
    if radar:cyl(x,0,z+h,.007,.02,'z','mund',8);xf(lambda:(plan([(.012,-.075),(.02,-.04),(.022,0),(.02,.04),(.012,.075),(.006,.075),(.013,0),(.006,-.075)],0,.03,'mund',mirror=False,bev=.001),box(-.004,0,.008,.03,.012,.01,'aufb',.001)),Matrix.Translation((x,0,z+h+.018))@Matrix.Rotation(.5,4,'Z'))
    tube([(x-b*.4,0,z+h),(x-b*.5,0,z+h+.09)],.0014,'reling',0);ball(x-b*.5,0,z+h+.09,.004,'red',seg=6)
def schlot(x,z,h,l=.09,w=.05,y=0):
    """verkleideter Schornstein mit Lamellen, Teamband und Abgasrohren"""
    P=[(l/2,w*.25),(l*.28,w/2),(-l*.36,w/2),(-l/2,w*.28)]
    xf(lambda:(plan(P,0,h,'aufb',top=[(a*.86-.012,b*.86) for a,b in P],bev=.003),plan([(a*.92-.0065,b*.94) for a,b in P],h*.58,h*.76,'teams',top=[(a*.905-.009,b*.915) for a,b in P],bev=0),plan([(a*.9-.012,b*.9) for a,b in P],h-.008,h+.004,'boot',bev=.001),[cyl(d,0,h,.0105,.016,'z','spur',10) for d in(-.026,0,.02) if abs(d)<l*.33],both(lambda s:[box(-l*.05,s*w*.475,h*(.18+i*.1),l*.4,.003,.006,'spur',0) for i in range(4)])),Matrix.Translation((x,y,z)))
def turm(x,z,s=1,n=1,rz=0,tm=False,el=5,L=.19,y=0,art='modern'):
    def f():
        cyl(0,0,-.004,.05,.012,'z','dach',22)
        if art=='modern':   # facettierter Tarnkappenturm
            plan([(.062,.018),(.035,.043),(-.045,.043),(-.06,.026)],.008,.034,'aufb',top=[(.056,.017),(.03,.042),(-.045,.042),(-.058,.025)],bev=.002);plan([(.056,.017),(.03,.042),(-.045,.042),(-.058,.025)],.034,.068,'teams' if tm else 'aufb',top=[(.012,.012),(.0,.026),(-.036,.026),(-.044,.017)],bev=.002);box(-.02,0,.066,.026,.024,.005,'dach',.001)
            B=[(0,.036)]
        else:               # Schlachtschiffturm: flach, breit, Mantelsäcke an den Rohren
            plan([(.085,.032),(.05,.062),(-.055,.066),(-.09,.044)],.006,.042,'aufb',top=[(.06,.03),(.04,.057),(-.055,.061),(-.086,.041)],bev=.003);plan([(.054,.027),(.036,.052),(-.053,.056),(-.082,.038)],.042,.046,'teams' if tm else 'dach',bev=.001);both(lambda q:(box(-.05,q*.066,.024,.02,.02,.012,'dach',.002),cyl(-.02,q*.03,.046,.007,.01,'z','dach',8)));box(-.062,0,.046,.018,.05,.008,'dach',.002)
            B=[((i-(n-1)/2)*.031,.026) for i in range(n)]
        if art=='modern' and n>1:B=[((i-(n-1)/2)*.02,.036) for i in range(n)]
        for yy,zz in B:
            M=Matrix.Translation((.03,yy,zz))@Matrix.Rotation(-math.radians(el),4,'Y');bl=art!='modern'
            xf(lambda:(cyl(.0,0,0,.0125 if bl else .011,.05,'x','canv' if bl else 'mund',12,r2=.0085),cyl(.045,0,0,.0076,L*.45,'x','mund',12,bev=0),cyl(.045+L*.44,0,0,.0056,L*.56,'x','mund',12,bev=0),cyl(.04+L*.98,0,0,.0074,.014,'x','boot',12,bev=0)),M)
    xf(f,Matrix.Translation((x,y,z))@Matrix.Rotation(math.radians(rz),4,'Z')@Matrix.Scale(s,4))
def nahb(x,y,z,rz=0):
    """Nahbereichsabwehr: weiße Radarkuppel, Rohrbündel"""
    xf(lambda:(cyl(0,0,0,.02,.012,'z','dach',12),box(0,0,.012,.03,.028,.022,'aufb',.003),cyl(-.002,0,.034,.013,.02,'z','white',12),ball(-.002,0,.054,.013,'white',seg=12),cyl(.012,0,.022,.006,.045,'x','boot',8)),Matrix.Translation((x,y,z))@Matrix.Rotation(math.radians(rz),4,'Z'))
def flakz(x,y,z,rz):xf(lambda:(cyl(0,0,0,.024,.014,'z','dach',14),plan([(.018,.012),(-.016,.018)],.014,.036,'aufb',top=.8,bev=.002),both(lambda q:cyl(.012,q*.007,.028,.0032,.055,'x','boot',6,bev=0))),Matrix.Translation((x,y,z))@Matrix.Rotation(math.radians(rz),4,'Z'))
def zellen(x,z,nx,ny,d=.03,m='aufb',tz=()):
    """Senkrechtstarter: Deckelfeld"""
    box(x,0,z,nx*d+.018,ny*d+.018,.012,'dach',.002)
    for i in range(nx):
        for j in range(ny):X,Y=x+(i-(nx-1)/2)*d,(j-(ny-1)/2)*d;box(X,Y,z+.012,d*.84,d*.84,.004,'teams' if (i,j) in tz else m,.0015);box(X-d*.3,Y,z+.016,.003,d*.5,.002,'boot',0)
def werfer(x,z,q=1,n=4,L=.15,el=16,rz=80,r=.0125):
    """Flugkörper-Behälter schräg nach außen, auf Gestell"""
    def f():
        for i in range(n):yy=((i%2)-.5)*r*2.4;zz=(i//2)*r*2.4;cyl(-L/2,yy,zz,r,L,'x','aufb',14,bev=.001);cyl(L/2-.002,yy,zz,r*1.12,.008,'x','dach',14,bev=0);cyl(L/2+.005,yy,zz,r*.86,.003,'x','red',12,bev=0);cyl(-L/2-.004,yy,zz,r*1.12,.008,'x','dach',14,bev=0)
        [box(d,0,-r*1.3,.012,r*5.2,r*4.4,'dach',.002) for d in(-L*.25,L*.2)]
    xf(f,Matrix.Translation((x,0,z+.034))@Matrix.Rotation(math.radians(rz*q),4,'Z')@Matrix.Rotation(-math.radians(el),4,'Y'))
def boje(x,y,z):cyl(x,y,z+.012,.011,.036,'x','white',12,cx=True,bev=.003);[cyl(x+d,y,z+.012,.0115,.003,'x','dach',12,cx=True,bev=0) for d in(-.01,.01)]
def beiboot(x,y,z,l=.12):
    """Schlauchboot im Davit"""
    P=[(-l/2,.016),(l*.2,.016),(l*.42,.009),(l*.5,0)];both(lambda s:tube([(x+a,y+s*b,z+.02) for a,b in P],.0075,'schlauch',2));plan([(l*.4,.006),(l*.2,.014),(-l*.48,.014)],z+.012,z+.018,'boot',bev=0,loc=(x,y,0));box(x-l*.12,y,z+.018,.025,.014,.018,'aufb',.002);box(x-l*.47,y,z+.012,.014,.016,.022,'boot',.002)
    s=1 if y>0 else -1;[tube([(x+d,y-s*.028,z),(x+d,y-s*.026,z+.055),(x+d,y,z+.062),(x+d,y,z+.03)],.003,'mund',1) for d in(-l*.3,l*.25)]
def landeplatz(x,z,r,hell=True):
    ring(x,0,z+.0015,r,'white',.0032);ring(x,0,z+.0015,r*.86,'teams',.007);both(lambda q:box(x,q*r*.3,z,.09*r/.1,.012,.0022,'white',0));box(x,0,z,.012,r*.6,.0022,'white',0)
def streifen(R,u,sl=.05,w=.05):   # breites Schrägband in Teamfarbe am Bug, schmaler weißer Strich
    R.patch(.015,u-.03,.8,.94,'teams',n=24);R.patch(u,u+w*1.35,.1,.97,'teams',sl);R.patch(u-.016,u-.006,.1,.97,'white',sl)
def reg(f):V[f.__name__]=f;STY[f.__name__]='N';return f

@reg
def boat(T,B):
    R=Rumpf(.98,.225,.075,1.75,.12,.86);R.kram(3,((-.2,.35),),16);R.reling(.05,.95);streifen(R,.7,.05,.07);R.nummer('27',.55,.5,.36);z=R.z(0)
    haus(-.0,z,.26,.15,.06,0,rel=False);haus(.03,z+.066,.15,.12,.055,1);haus(-.11,z+.066,.08,.09,.03,0,tuer=False);gitter(-.03,z+.125,.13,.022,.06);both(lambda q:werfer(-.27,z,q,2,.14,14,62,.016));box(-.41,0,z,.09,.13,.022,'dach',.003);[box(-.44+i*.012,0,z+.022,.005,.11,.004,'boot',0) for i in range(6)];nahb(-.135,0,z+.1,180);both(lambda q:(boje(-.1,q*.088,z),box(.02,q*.077,z+.02,.13,.003,.02,'teams',0)))
    group(T);turm(.24,R.z(.24)+.002,.85,1,tm=True,L=.15);return dict(sea=1,s=.95,piv=(.24,0))
@reg
def dest(T,B):
    R=Rumpf(1.46,.265,.095,1.65,.16,.82);R.kram(5,((-.45,.5),),26);R.reling();streifen(R,.75);R.nummer('184',.6,.46,.38);z=R.z(0)
    haus(-.06,z,.6,.19,.055,0,rel=True);haus(.15,z+.061,.2,.175,.06,0,rel=False);haus(.155,z+.127,.15,.15,.052,1,rel=True);haus(.12,z+.185,.07,.08,.03,0,tuer=False);gitter(.075,z+.19,.2,.032,.085);schlot(-.06,z+.061,.12,.1,.065);schlot(-.24,z+.061,.1,.085,.06)
    both(lambda q:(werfer(-.15,z+.055,q,4,.13),beiboot(-.02,q*.112,z,.12),[boje(-.32-i*.045,q*.1,z) for i in range(3)],flakz(.17,q*.105,z+.061,q*35),box(-.1,q*.0965,z+.012,.32,.002,.026,'teams',0)));haus(-.35,z,.12,.15,.07,0,rel=True);nahb(-.35,0,z+.076,180);cyl(-.29,0,z+.061,.016,.03,'z','aufb',12);ball(-.29,0,z+.1,.024,'white',seg=14)
    turm(-.5,R.z(-.5),.95,1,180);landeplatz(-.63,R.z(-.63),.062);zellen(.265,R.z(.265),2,3,.026)
    group(T);turm(.39,R.z(.39)+.002,1.15,1,tm=True,L=.2);return dict(sea=1,s=1.0,piv=(.39,0))
@reg
def frig(T,B):
    R=Rumpf(1.36,.25,.092,1.6,.15,.85);R.kram(8,((-.2,.45),),20,.22);R.reling(.0,.97);streifen(R,.77);R.nummer('61',.65,.48,.36);z=R.z(0)
    haus(.13,z,.26,.225,.085,0,f=.86,nei=.04);haus(.15,z+.091,.18,.17,.055,1,rel=True)
    plan([(.05,.035),(.02,.05),(-.05,.045)],z+.15,z+.25,'aufb',top=[(.02,.014),(.008,.02),(-.022,.018)],bev=.003,loc=(.09,0,0));[box(.09+.034,0,z+.185,.012,.04,.034,'glass',.001,(0,-14,0))];ball(.083,0,z+.27,.03,'white',seg=16);both(lambda q:tube([(.08,0,z+.235),(.08,q*.075,z+.24)],.0028,'mund',1));tube([(.055,0,z+.25),(.05,0,z+.36)],.0016,'reling',0)
    haus(-.13,z,.24,.2,.06,0,rel=False);schlot(-.1,z+.066,.09,.11,.075);both(lambda q:(werfer(.0,z+.0,q,4,.13,14),beiboot(-.13,q*.112,z,.1),box(.13,q*.111,z+.02,.2,.003,.028,'teams',0)))
    haus(-.31,z,.14,.19,.085,0,nei=.0,tuer=False);box(-.384,0,z+.004,.004,.12,.068,'dach',0);[box(-.387,0,z+.012+i*.013,.003,.114,.003,'aufb',0) for i in range(5)];nahb(-.29,0,z+.091,180);x=-.53;plan([(x+.14,.102),(x-.13,.096)],z-.002,z+.001,'spur',bev=0);landeplatz(x,z,.078);zellen(.285,R.z(.285),2,4,.024,tz=((0,0),(0,3)))
    group(T);w=R.z(.4);cyl(.37,0,w,.042,.03,'z','dach',18);both(lambda q:xf(lambda:(box(0,0,-.028,.13,.042,.056,'aufb',.003),box(0,q*.022,-.02,.09,.002,.032,'teams',0),[cyl(.064,(j-.5)*.019,(i-.5)*.026,.0085,.005,'x','red',10,bev=0) for i in(0,1) for j in(0,1)]),Matrix.Translation((.375,q*.045,w+.062))@Matrix.Rotation(-math.radians(18),4,'Y')));box(.37,0,w+.03,.05,.05,.05,'aufb',.004);return dict(sea=1,s=1.0,piv=(.37,0))
@reg
def cruiser(T,B):
    R=Rumpf(1.8,.36,.115,1.5,.17,.62,.4,deck='teak');R.kram(11,((-.8,.75),),34);R.reling();streifen(R,.79,.045,.04);R.nummer('09',.7,.42,.4);z=R.z(0);t=lambda *a,**k:turm(*a,art='alt',L=.2,**k)
    t(.55,R.z(.55)+.002,1.2,3);cyl(.355,0,R.z(.355),.072,.05,'z','aufb',24);t(.355,R.z(.355)+.05,1.2,3,tm=True);t(-.57,R.z(-.57)+.002,1.2,3,180,tm=True)
    haus(-.06,z,.66,.24,.05,0,rel=True);haus(.17,z+.056,.18,.2,.06,0,rel=False);haus(.165,z+.122,.15,.16,.05,1,rel=True);haus(.15,z+.178,.1,.115,.045,.6,rel=False);cyl(.145,0,z+.228,.026,.04,'z','aufb',16);box(.145,0,z+.262,.024,.12,.014,'dach',.003);gitter(.08,z+.18,.2,.034,.09);schlot(-.01,z+.056,.15,.12,.08);schlot(-.19,z+.056,.135,.11,.075);haus(-.33,z+.0,.14,.17,.11,0,rel=True);cyl(-.33,0,z+.116,.02,.035,'z','aufb',14);box(-.33,0,z+.15,.02,.09,.012,'dach',.002);gitter(-.27,z+.116,.12,.022,.055,False)
    both(lambda q:([turm(x,z+.05,.5,2,q*70,L=.11,y=q*.128) for x in(.1,-.03,-.16)],[flakz(x,q*.152,z,q*80) for x in(.25,.03,-.1,-.25,-.4)],beiboot(-.26,q*.118,z+.05,.12),[boje(-.45-i*.045,q*.135,z) for i in range(2)],box(-.06,q*.1212,z+.01,.5,.002,.026,'teams',0)))
    for x in(.75,-.72,-.78):box(x,0,R.z(x),.03,.05,.008,'dach',.002)
    return dict(sea=1,s=1.0)
@reg
def mship(T,B):
    R=Rumpf(1.86,.35,.12,1.45,.18,.86);R.kram(14,((-.8,.7),),30);R.reling();streifen(R,.8,.045,.045);R.nummer('302',.68,.42,.4);z=R.z(0)
    haus(-.09,z,.34,.31,.1,0,f=.84,nei=.045);haus(-.05,z+.106,.22,.22,.075,1,f=.86,rel=True);plan([(.07,.05),(.03,.07),(-.07,.06)],z+.185,z+.3,'aufb',top=[(.03,.022),(.015,.03),(-.03,.026)],bev=.003,loc=(-.07,0,0));box(-.017,0,z+.225,.012,.055,.045,'glass',.001,(0,-19,0));both(lambda q:box(-.068,q*.049,z+.225,.055,.008,.042,'glass',.001,(q*-20,0,0)));ball(-.07,0,z+.322,.034,'white',seg=16);tube([(-.1,0,z+.3),(-.105,0,z+.42)],.0018,'reling',0);both(lambda q:tube([(-.075,0,z+.29),(-.075,q*.09,z+.295)],.003,'mund',1))
    zellen(.33,R.z(.33),8,5,.043,tz=[(i,j) for i in(0,7) for j in range(5)]);turm(.64,R.z(.64),1.0,1,L=.17);schlot(-.24,z+.09,.1,.12,.1);zellen(-.42,z,4,5,.042,tz=[(i,2) for i in range(4)]);both(lambda q:(werfer(-.55-q*.036,z,q,4,.16,16),beiboot(-.16,q*.155,z,.0+.11),nahb(-.27,q*.11,z+.1,q*150),box(-.09,q*.1535,z+.02,.24,.003,.032,'teams',0)));x=-.76;plan([(x+.13,.145),(x-.13,.135)],z-.002,z+.002,'spur',bev=0);landeplatz(x,z+.002,.095);return dict(sea=1,s=1.0)
@reg
def sub(T,B):
    P=[(-.78,.006),(-.7,.026),(-.6,.047),(-.45,.07),(-.25,.084),(0,.088),(.35,.088),(.52,.082),(.64,.068),(.72,.048),(.765,.026),(.78,.004)];n=18;z0=-.022
    A=[[(x,math.cos(k*math.pi/n)*r,z0+math.sin(k*math.pi/n)*r) for k in range(n+1)] for x,r in P];mesh([p for a in A for p in a],[(i*(n+1)+j,i*(n+1)+j+1,(i+1)*(n+1)+j+1,(i+1)*(n+1)+j) for i in range(len(P)-1) for j in range(n)],'schwarz',0,smooth=True)
    w=[(x,math.sqrt(max(1e-6,r*r-z0*z0))) for x,r in P if r>-z0];schaum([(x,-y) for x,y in w]+[(x,y) for x,y in reversed(w)],.013)
    d=[(.56,.012),(.5,.028),(-.38,.028),(-.52,.008)];plan(d,.05,.068,'schwarz',top=[(a*.985,b*.86) for a,b in d],bev=.002);plan([(a*.96,b*.7) for a,b in d],.068,.0695,'spur',bev=0);[box(.44-i*.05,0,.0693,.004,.034,.0012,'mund',0) for i in range(18)]
    S=[(.27,.004),(.245,.022),(.17,.031),(.07,.026),(.02,.005)];plan(S,.055,.175,'schwarz',top=[(.262,.004),(.238,.019),(.168,.026),(.075,.022),(.035,.005)],bev=.004);plan([(.2,.018),(.165,.022),(.1,.02)],.175,.178,'teams',bev=0);both(lambda q:(plan([(.2,q*.02),(.185,q*.13),(.145,q*.13),(.13,q*.02)],.118,.126,'schwarz',mirror=False,bev=.002),box(.165,q*.128,.1175,.04,.008,.01,'teams',0),box(.15,q*.029,.075,.09,.003,.03,'teams',.0)));[box(.245,s*.0125,.15,.004,.009,.011,'glass',0,(0,0,s*40)) for s in(-1,1)]
    tube([(.15,0,.17),(.15,0,.285)],.0045,'mund',1);box(.155,0,.28,.014,.01,.012,'glass',.001);tube([(.12,.006,.17),(.12,.006,.25)],.0038,'mund',1);tube([(.09,-.004,.17),(.09,-.004,.33)],.0016,'reling',0);cyl(.18,0,.175,.008,.03,'z','mund',10)
    prof([(-.6,.02),(-.71,.02),(-.735,.12),(-.68,.12)],-.005,.005,'schwarz',.002);prof([(-.688,.095),(-.73,.095),(-.735,.12),(-.68,.12)],-.0056,.0056,'teams',0);both(lambda q:(plan([(-.6,q*.03),(-.66,q*.13),(-.7,q*.13),(-.7,q*.02)],-.006,.002,'schwarz',mirror=False,bev=.001),[cyl(x,q*.052,.045,.006,.004,'z','mund',10,bev=0) for x in(.42,.33,-.1,-.2,-.3)]));[cyl(x,0,.068,.013,.004,'z','mund',14) for x in(.4,-.14,-.34)];[box(.36-i*.0-.0,s*.075,.012,.12,.002,.004,'white',0) for i in(0,) for s in(-1,1)];return dict(sea=1,s=1.0)
@reg
def lst(T,B):
    """Landungsschiff: offene Ladewanne, Bugklappe, Brücke am Heck (Ladefläche z=.17)"""
    A=[(-.74,.19,.2),(-.7,.215,.2),(.3,.215,.2),(.5,.205,.215),(.62,.185,.235)]
    for q in(1,-1):
        o=[(x,q*y,z) for x,y,z in A];v=[(x-(.05 if x>.6 else 0),y*.95,-.03) for x,y,z in o]+[(x-(.04 if x>.6 else 0),y*.97,.016) for x,y,z in o]+o+[(x,y-q*.035,z) for x,y,z in o]+[(x,y-q*.035,.165) for x,y,z in o];n=len(A)
        for j,m in((0,'boot'),(1,'rumpf'),(2,'dach'),(3,'aufb')):mesh([p for p in v[j*n:(j+2)*n]],[(i,i+1,n+i+1,n+i) for i in range(n-1)],m,0)
        box(-.0,q*.217,.075,.62,.003,.05,'teams',0);box(-.0,q*.217,.066,.62,.003,.005,'white',0);[box(-.55+i*.09,q*.2,.2,.035,.018,.012,'dach',.002) for i in range(11)];[cyl(-.6+i*.05,q*.21,.2,.0016,.026,'z','reling',4,bev=0) for i in range(23)];tube([(-.62,q*.21,.226),(.5,q*.205,.232)],.0014,'reling',0)
        [box(-.5+i*.1,q*.2185,.03,.008,.006,.16,'rumpf',.001) for i in range(11)];[box(x,q*.217,.02,.006,.003,.1,'rostf',0) for x in(-.42,-.13,.18,.41)]
    mesh([(-.74,.19*q,z) for z in(-.03,.2) for q in(1,-1)],[(0,1,3,2)],'rumpf',0);plan([(.6,.16),(-.7,.18)],.155,.168,'belag',bev=0);[box(-.42+i*.09,0,.168,.006,.33,.0016,'mund',0) for i in range(12)];both(lambda q:(box(.08,q*.06,.1685,.95,.008,.0014,'crane',0),box(.1,q*.12,.1685,.9,.03,.001,'spur',0)))
    mesh([(.572-(.02 if z<0 else 0),q*.178,z) for z in(-.03,.166) for q in(1,-1)],[(0,1,3,2)],'rumpf',0)
    prof([(.585,.05),(.61,.05),(.74,.27),(.72,.28)],-.165,.165,'rumpf',.004);[prof([(.58,.07),(.6,.07),(.712,.268),(.696,.268)],s*.05-.006,s*.05+.006,'dach',.001) for s in(-2.6,-1.3,0,1.3,2.6)];box(.715,0,.262,.02,.31,.014,'haz',.002);both(lambda q:tube([(.5,q*.19,.235),(.7,q*.165,.27)],.003,'mund',1))
    haus(-.6,.165,.2,.37,.08,0,nei=.0);haus(-.6,.251,.16,.26,.06,1,rel=True);haus(-.62,.317,.08,.1,.03,0,tuer=False);gitter(-.64,.35,.13,.022,.065);both(lambda q:(schlot(-.67,.251,.075,.05,.035,q*.15),flakz(-.55,q*.16,.251,q*20),boje(-.62,q*.196,.2),box(-.6,q*.186,.19,.12,.003,.035,'teams',0)))
    schaum([(-.745,-.185),(-.6,-.21),(-.2,-.21),(.2,-.21),(.45,-.2),(.575,-.175),(.585,-.08),(.585,.08),(.575,.175),(.45,.2),(.2,.21),(-.2,.21),(-.6,.21),(-.745,.185)],.015);return dict(sea=1,s=1.0)
@reg
def rship(T,B):
    """Werkstattschiff: zwei Gitterkräne, Werkhalle, Container, Landeplatz"""
    R=Rumpf(1.5,.35,.11,1.5,.12,.88);R.kram(21,((-.75,.7),),24);R.reling();streifen(R,.77);R.nummer('44',.67,.45,.38);z=R.z(0)
    haus(-.42,z,.24,.29,.07,0,rel=False);haus(-.41,z+.076,.18,.24,.06,1,rel=True);haus(-.44,z+.142,.08,.1,.035,0,tuer=False);gitter(-.44,z+.18,.14,.024,.07);schlot(-.56,z+.05,.13,.07,.075)
    haus(-.1,z,.2,.2,.075,0,nei=0);[box(-.18+i*.022,0,z+.081,.012,.17,.006,'mund',.001) for i in range(8)];box(.003,0,z+.004,.004,.12,.055,'boot',0);box(.02,0,z,.04,.14,.002,'haz',0)
    def kran(x,a,q):
        cyl(x,q,z,.034,.05,'z','dach',18);box(x,q,z+.05,.062,.06,.05,'crane',.004);w=.36
        def f():
            box(-.045,0,-.012,.05,.05,.034,'dach',.003);C=[(.012,.012),(-.012,.012),(-.012,-.012),(.012,-.012)];pt=lambda t,c:(.02+w*t,c[0]*(1-.55*t)*1.3,.03+t*.17+c[1]*(1-.4*t))
            for c in C:tube([pt(0,c),pt(1,c)],.0036,'crane',1)
            for k in range(9):
                for i in range(4):tube([pt(k/9,C[i]),pt((k+1)/9,C[(i+1)%4])],.0019,'crane',0)
            tube([(.0,0,.1),(.38,0,.2)],.0016,'boot',0);tube([(-.03,0,.03),(0,0,.1),(.02,0,.03)],.0045,'crane',1);tube([(.38,0,.2),(.38,0,.05)],.0016,'boot',0);box(.38,0,.035,.012,.01,.018,'haz',.001);box(.015,.036,.0,.03,.02,.034,'glass',.002)
        xf(f,Matrix.Translation((x,q,z+.09))@Matrix.Rotation(a,4,'Z'))
    kran(.36,2.75,.0);kran(-.24,.42,-.0)
    for i,(x,y,m) in enumerate(((.12,.075,'teams'),(.12,.03,'schlauch'),(.24,-.08,'aufb'),(.13,-.08,'teams'))):
        box(x,y,z,.1,.038,.04,m,.002);[box(x-.042+k*.012,y,z+.0,.003,.0395,.04,m,0) for k in range(8)]
    x=.545;w=R.z(x);cyl(x-.04,0,w,.05,.003,'z','spur',24);box(x-.04,0,w+.003,.06,.017,.001,'red',0);box(x-.04,0,w+.003,.017,.06,.001,'red',0);both(lambda q:(beiboot(-.27,q*.152,z,.1),nahb(-.34,q*.09,z+.142,q*120),box(-.42,q*.1452,z+.018,.16,.003,.032,'teams',0),[roll(.2+i*.04,q*.145,z,.03,.011,'canv','x') for i in range(3)]));return dict(sea=1,s=1.0)
def insel(x,y,z):
    def f():
        haus(0,z,.36,.12,.075,0,nei=.01);haus(.02,z+.081,.28,.112,.05,1);haus(.03,z+.137,.2,.1,.05,1,rel=True);haus(.03,z+.193,.1,.075,.03,.5);schlot(-.11,z+.081,.115,.1,.07);gitter(.0,z+.2,.17,.026,.065);cyl(-.17,0,z+.081,.012,.05,'z','aufb',10);ball(-.17,0,z+.14,.022,'white',seg=14);both(lambda q:(box(.06,q*.0595,z+.022,.16,.003,.036,'teams',0),[box(-.13+i*.03,q*.06,z+.05,.014,.003,.01,'lit',0) for i in range(5)]));ball(.1,.035,z+.225,.014,'white',seg=10)
    xf(f,Matrix.Translation((x,y,0)))
def traktor(x,y,z,rz,m='crane'):xf(lambda:(box(0,0,.006,.045,.028,.014,m,.002),box(-.01,0,.02,.016,.02,.01,'boot',.001),[box(a,b,0,.012,.006,.01,'spur',0) for a in(-.014,.014) for b in(-.012,.012)]),Matrix.Translation((x,y,z))@Matrix.Rotation(rz,4,'Z'))
def mannschaft(P,z):
    for i,(x,y) in enumerate(P):cyl(x,y,z,.0042,.018,'z',('schlauch','crane','white','teams')[i%4],6,bev=0);ball(x,y,z+.021,.004,'white',seg=6)
def seiten(D,z0,z1,n,q=1):
    """Galerien und Netze unter der Deckskante"""
    for i in range(len(D)-1):
        a,b=D[i],D[i+1];l=math.hypot(b[0]-a[0],b[1]-a[1])
        for k in range(int(l/.035)):t=k/max(1,int(l/.035));x,y=a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t;tube([(x*.997,y*.985,z1-.01),(x*1.004,y*1.05,z1-.018)],.0013,'reling',0)
        tube([(a[0]*1.004,a[1]*1.05,z1-.018),(b[0]*1.004,b[1]*1.05,z1-.018)],.0015,'reling',0)
@reg
def carr(T,B):
    """Flugzeugträger: Schrägdeck, Katapulte, Fangseile, Aufzüge, Hangartore, Insel an Steuerbord (Deck z=.27)"""
    R=Rumpf(2.72,.44,.17,1.25,.2,.85,.45,foam=.02);z=.27;R.nummer('05',.86,.42,.36);R.patch(.1,.62,.2,.42,'teams');R.patch(.1,.62,.15,.17,'white')
    for u in(.08,.2,.33,.46,.6,.74):R.patch(u,u+.0028,.05,.9,'rostf',off=.0014,n=1)
    D=[(1.3,.08),(1.2,.17),(.55,.235),(.36,.37),(-.62,.37),(-.88,.27),(-1.33,.25),(-1.33,-.25),(-.3,-.26),(-.24,-.36),(.42,-.36),(.52,-.24),(1.2,-.15),(1.3,-.08)]
    plan([(x*.95,y*.8) for x,y in D],.15,z-.03,'aufb',top=[(x*.985,y*.95) for x,y in D],mirror=False,bev=0);plan(D,z-.03,z,'belag',mirror=False,bev=.004);plan([(x*1.001,y*1.004) for x,y in D],z-.01,z-.004,'aufb',mirror=False,bev=0);seiten(D+D[:1],0,z,0);e=z+.0006
    both(lambda q:[(box(x,q*(.205 if abs(x)>.6 else .27),.165,.2,.05,.06,'spur',.002),[box(x-.07+i*.035,q*(.232 if abs(x)>.6 else .296),.2,.012,.003,.008,'lit',0) for i in range(5)]) for x in((-.95,-.5,.2,.7) if q>0 else (-.95,-.62,.34))])
    M=Matrix.Translation((-.25,.12,0))@Matrix.Rotation(math.radians(8),4,'Z')
    def bahn():
        box(-.225,.112,e,1.61,.008,.0012,'white',0);box(0,-.112,e,2.06,.008,.0012,'white',0)
        [box(-.93+k*.145,0,e,.085,.011,.0012,'white',0) for k in range(11)];[box(-.62+i*.0,q*.035+d,e-.0002,.75-abs(d)*8,.012,.0008,'spur',0) for i in(0,) for q in(1,-1) for d in(-.014,.004,.02)];[tube([(-.72+i*.085,-.108,e+.003),(-.72+i*.085,.108,e+.003)],.0018,'reling',0) for i in range(4)];[box(-1.0,(k-4)*.024,e,.05,.012,.0012,'white',0) for k in range(9)]
    xf(bahn,M)
    for q,x0 in((.06,.82),(-.07,.82)):box(x0,q,e,.78,.012,.001,'spur',0);box(x0,q,e+.0008,.78,.003,.001,'mund',0);box(x0-.42,q,e,.012,.1,.004,'dach',.001);[box(x0-.36+k*.09,q+.02,e,.03,.003,.001,'crane',0) for k in range(9)]
    for x,y in((.34,-.285),(-.62,-.185),(.05,.31)):box(x,y,e,.2,.13,.0012,'haz',0);box(x,y,e+.0006,.186,.117,.0012,'dach',0);box(x,y,e+.0014,.15,.004,.0008,'white',0)
    box(1.2,0,e,.05,.27,.0012,'teams',0);box(1.16,0,e,.008,.29,.0012,'white',0);box(-1.28,0,e,.06,.46,.0012,'teams',0);box(-1.235,0,e,.008,.46,.0012,'white',0);both(lambda q:box(-.0,q*.0,e,.0,.0,.0,'white',0)) if 0 else None
    insel(-.12,-.29,z);[traktor(*p) for p in((-.4,-.31,z,.3),(-.47,-.285,z,1.2,'teams'),(.13,-.31,z,2.2),(.19,-.29,z,.2,'red'),(.5,-.17,z,.5))];mannschaft([(.42,-.12),(.45,-.1),(.4,.02),(-.35,-.2),(-.33,-.17),(.2,-.22),(.62,.0),(-.9,-.19),(-.87,-.2),(.24,-.235),(.7,-.12)],z);box(-.53,-.3,z,.05,.03,.03,'crane',.003)
    for x,y,a in((-1.2,.27,120),(-1.2,-.27,-120),(.62,.255,60),(.66,-.25,-60)):box(x,y,z-.06,.09,.05,.03,'aufb',.003);nahb(x,y,z-.03,a)
    return dict(sea=1,s=1.0,px=104,SZ=420)
@reg
def hcar(T,B):
    """Helikopterträger: durchgehendes Deck mit fünf Landekreisen (Deck z=.25)"""
    R=Rumpf(2.12,.46,.16,1.25,.15,.9,.45,foam=.02);z=.25;R.nummer('38',.84,.45,.35);R.patch(.1,.66,.2,.44,'teams');R.patch(.1,.66,.14,.165,'white')
    for u in(.07,.22,.38,.52,.66,.78):R.patch(u,u+.0032,.05,.9,'rostf',off=.0014,n=1)
    D=[(1.01,.1),(.9,.22),(-.98,.29),(-1.03,.25),(-1.03,-.25),(-.98,-.29),(.9,-.22),(1.01,-.1)];plan([(x*.95,y*.82) for x,y in D],.14,z-.028,'aufb',top=[(x*.985,y*.95) for x,y in D],mirror=False,bev=0);plan(D,z-.028,z,'belag',mirror=False,bev=.004);plan([(x*1.001,y*1.004) for x,y in D],z-.01,z-.004,'aufb',mirror=False,bev=0);seiten(D+D[:1],0,z,0);e=z+.0006
    both(lambda q:[(box(x,q*.225,.16,.18,.05,.05,'spur',.002),[box(x-.06+i*.03,q*.2515,.19,.011,.003,.008,'lit',0) for i in range(5)]) for x in(-.7,-.25,.2,.6)])
    for x in(.68,.3,-.08,-.46,-.82):
        cyl(x,.06,e,.118,.0006,'z','spur',32,bev=0);ring(x,.06,e+.001,.132,'white',.003);ring(x,.06,e+.001,.118,'teams',.006);both(lambda q:box(x,.06+q*.032,e+.0006,.085,.011,.001,'white',0));box(x,.06,e+.0006,.011,.064,.001,'white',0)
    [box(-.95+k*.09,.225,e,.05,.007,.001,'crane',0) for k in range(21)];[box(-.95+k*.09,-.1,e,.05,.005,.001,'white',0) for k in range(21) if abs(-.95+k*.09-.02)>.2]
    box(.95,0,e,.05,.26,.0012,'teams',0);box(-.995,0,e,.05,.46,.0012,'teams',0);box(-.6,-.2,e,.17,.12,.0012,'haz',0);box(-.6,-.2,e+.0006,.156,.106,.0012,'dach',0)
    insel(.02,-.215,z);[traktor(*p) for p in((-.3,-.21,z,.3),(-.38,-.23,z,1.3,'teams'),(.3,-.2,z,2.0),(.38,-.17,z,.4,'red'))];mannschaft([(.5,-.07),(.12,.17),(-.27,-.09),(-.25,-.12),(-.64,.2),(.48,.19),(.33,-.13),(-.7,-.1)],z);both(lambda q:(nahb(-.93,q*.25,z,q*130),xf(lambda:(box(0,0,0,.07,.06,.02,'dach',.002),werfer(0,-.012,1,4,.08,16,0,.009)),Matrix.Translation((.84,q*.2,z))@Matrix.Rotation(q*.7,4,'Z'))));prof([(-1.03,.03),(-1.085,.06),(-1.085,.15),(-1.03,.17)],-.15,.15,'dach',.003);return dict(sea=1,s=1.0,px=112,SZ=380)
