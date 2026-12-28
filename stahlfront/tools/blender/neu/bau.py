# Gebäude der neuen Grafik (eigene Entwürfe). Vorderseite (Ausfahrt, Tor) = -y, rechte Sichtseite = +x, Mitte = (0,0), 1 = 1 Feld.
import math,random
import kit
from kit import *
from units import spikes,cab
V={};SIZE={}
def bau(w,h):
    def d(f):V[f.__name__]=f;SIZE[f.__name__]=(w,h);return f
    return d
def G():return kit.STYLE=='G'
def T_(L):return group(L)
DEF.update({
 'Aw':dict(run=.55,seam=1.35,col=(.36,.28,.172),rough=.68,wear=.6,edge=(.62,.52,.36),var=.14,dust=.45,chip=(.12,.1,.075),oil=.2),
 'Ar':dict(seam=1.5,col=(.105,.1,.085),rough=.7,wear=.4,edge=(.3,.3,.27),var=.14,dust=.5,oil=.3),
 'Gw':dict(run=.8,seam=1.35,col=(.082,.066,.058),rough=.5,metal=.2,wear=.7,edge=(.42,.34,.28),var=.14,dust=.45,chip=(.15,.06,.03)),
 'Gr':dict(run=.5,seam=1.5,col=(.15,.042,.022),rough=.62,wear=.5,edge=(.32,.19,.13),var=.16,dust=.45,oil=.4),
 'cy':dict(col=(.05,.4,.45),emit=(.08,.78,.86),es=1.1),
 'fl':dict(col=(.135,.128,.112),rough=.9,wear=.3,edge=(.34,.33,.29),dust=.55,seam=2.1,run=.2,oil=.7,var=.12),
 'sand':dict(col=(.27,.22,.135),rough=.95,wear=.05,edge=(.3,.25,.17),dust=.3,var=.2),
 'cry':dict(col=(.62,.3,.03),rough=.08,wear=.6,edge=(1,.8,.4),dust=0,grime=.5,var=.3,oil=0)})
BARE=[False]
def mt(k):return {'w':kit.STYLE+'w','r':kit.STYLE+'r'}.get(k,k)
def band(P,d,m,bev=.004):
    """Platte auf einer Wandfläche: P = vier Ecken (u,v), d = Dicke nach außen"""
    v=[(u,.004,w) for u,w in P]+[(u,-d,w) for u,w in P];return mesh(v,[(0,1,2,3),(4,5,6,7)]+[(i,(i+1)%4,4+(i+1)%4,4+i) for i in range(4)],m,bev,1)
def wand(x,y,z,side,W,L,k,tilt=0,seed=0):
    """Panzerwand ausstatten: Eckpfosten, Sockel, Gesims, Platten, Gitter, Leuchtschlitze. W = Breite unten, k = Breite oben/unten, L = Höhe entlang der Wand"""
    if BARE[0] or W<.3 or L<.16:return
    rn=random.Random(int(x*977+y*331+z*71+W*53+seed)*7+(side=='r'));e=lambda v:W/2*(1-(1-k)*v/L);d2=mt('r')
    def f():
        p=min(.055,W*.07);sk=min(.075,L*.2);tp=min(.05,L*.13)
        both(lambda s:band([(s*e(0),0),(s*(e(0)-p),0),(s*(e(L)-p*.8),L),(s*e(L),L)],.016,d2,.005))
        band([(-e(0),0),(e(0),0),(e(sk),sk),(-e(sk),sk)],.02,d2,.006);band([(-e(L-tp),L-tp),(e(L-tp),L-tp),(e(L),L),(-e(L),L)],.02,d2,.005)
        if W>.5:hz=W*.16;u=rn.choice((-1,1))*W*.27;band([(u-hz,sk*.15),(u+hz,sk*.15),(u+hz,sk*.85),(u-hz,sk*.85)],.0225,'haz',0)
        h=L-sk-tp;ro=max(1,round(h/.17));n=max(1,round((W*k-2*p)/.17))
        for j in range(ro):
            for i in range(n):
                v0=sk+h*j/ro+.008;v1=sk+h*(j+1)/ro-.008;q=(2*e((v0+v1)/2)-2*p)/n;u0=-q*n/2+i*q+.007;u1=u0+q-.014;r=rn.random();c=(u0+u1)/2;w=(v0+v1)/2
                if r<.52:band([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],.009,mt('w'),.003)
                elif r<.66:
                    band([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],.012,'b2',.003);m=max(3,int((v1-v0)/.022));[band([(u0+.012,v0+.01+a*(v1-v0-.02)/m),(u1-.012,v0+.01+a*(v1-v0-.02)/m),(u1-.012,v0+.01+(a+.5)*(v1-v0-.02)/m),(u0+.012,v0+.01+(a+.5)*(v1-v0-.02)/m)],.018,'gun',0) for a in range(m)]
                elif r<.76:band([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],.009,mt('w'),.003);band([(c-q*.3,w-.013),(c+q*.3,w-.013),(c+q*.3,w+.013),(c-q*.3,w+.013)],.012,'gun',.002);band([(c-q*.26,w-.007),(c+q*.26,w-.007),(c+q*.26,w+.007),(c-q*.26,w+.007)],.0135,'lit' if not G() else 'hot',0)
                elif r<.86:box(c,-.014,v0+.02,q*.45,.028,(v1-v0)*.6,'b2',.005);tube([(c,-.02,v0+.01),(c,-.02,sk*.6)],.005,'gun',1)
        if W>.7 and rn.random()<.8:u=(rn.random()-.5)*W*.5;tube([(u,-.02,.01),(u,-.02,L+.012),(u,.03,L+.012)],.011,'steel',2);[box(u,-.02,L*q,.034,.024,.014,'gun',.002) for q in(.3,.75)]
    xf(f,Matrix.Translation((x,y,z))@Matrix.Rotation(math.radians(90 if side=='r' else 0),4,'Z')@Matrix.Rotation(-tilt,4,'X'))
def dach(x,y,z,sx,sy):
    """Dachtechnik entlang der hinteren Kanten: Lüfter, Leitungen, Kästen, Luken"""
    if sx*sy<.5:return
    rn=random.Random(int(x*91+y*37+sx*511+z*13));tube([(x-sx*.44,y-sy*.36,z+.018),(x-sx*.44,y+sy*.42,z+.018),(x+sx*.4,y+sy*.42,z+.018)],.013,'steel',2);tube([(x-sx*.4,y-sy*.3,z+.014),(x-sx*.4,y+sy*.38,z+.014),(x+sx*.42,y+sy*.38,z+.014)],.009,'rust',2)
    for i in range(int((sx+sy)/.32)):
        a=rn.random();u=x+(a-.5)*sx*.72;v=y+sy*.3*rn.choice((-1,1));q=rn.random()
        if q<.4:box(u,v,z,.12,.09,.035,'b2',.006);[box(u,v-.03+.02*j,z+.035,.1,.008,.006,'gun',0) for j in range(4)]
        elif q<.7:cyl(u,v,z,.035,.05,'z','gun',14);cyl(u,v,z+.05,.05,.014,'z','b2',14)
        else:box(u,v,z,.15,.12,.012,mt('w'),.004);box(u,v,z+.012,.05,.012,.012,'steel',.002)
def vol(x,y,z,sx,sy,sz,m='w',t=.92,bev=.016,ty=None):
    a,b=sx/2,sy/2;q=t if ty is None else ty
    if m=='w':
        for sd,W,n,kk,qq in(('f',sx,b,t,q),('r',sy,a,q,t)):o=n*(1-qq);wand(x+(a if sd=='r' else 0),y-(b if sd=='f' else 0),z,sd,W,math.hypot(sz,o),kk,math.atan2(o,sz))
    return plan([(x+a,y-b),(x+a,y+b),(x-a,y+b),(x-a,y-b)],z,z+sz,mt(m),top=[(x+a*t,y-b*q),(x+a*t,y+b*q),(x-a*t,y+b*q),(x-a*t,y-b*q)],mirror=False,bev=bev)
def bx(x,y,z,sx,sy,sz,m='r',bev=.008,rot=None):return box(x,y,z,sx,sy,sz,mt(m),bev,rot)
def rim(x,y,z,sx,sy,w=.045,h=.05,m='r'):
    dach(x,y,z,sx-2*w,sy-2*w)
    for s in(-1,1):bx(x,y+s*(sy/2-w/2),z,sx,w,h,m,.006);bx(x+s*(sx/2-w/2),y,z,w,sy-2*w,h,m,.006)
def at(fn,x,y,z,side='f',rz=0):xf(fn,Matrix.Translation((x,y,z))@Matrix.Rotation(math.radians(rz+(90 if side=='r' else 0)),4,'Z'))
def door(x,y,z,w,h,side='f',m='b2',n=6,lamps=True):
    def f():
        bx(0,.01,0,w+.1,.06,h+.06,'w',.008);box(0,-.022,0,w,.02,h,'dark',0);[box(0,-.036,.01+i*(h-.02)/n,w-.02,.014,(h-.02)/n-.008,m,.003) for i in range(n)]
        both(lambda s:(box(s*(w/2+.03),-.035,0,.035,.05,h+.03,'gun',.004),box(s*(w/2+.03),-.062,.0,.03,.004,.09,'haz',0)));box(0,-.035,h+.005,w+.1,.055,.03,'gun',.004)
        if lamps:both(lambda s:(box(s*w*.32,-.066,h+.012,.04,.012,.014,'lit',0)))
    at(f,x,y,z,side)
def win(x,y,z,w,h,side='f',n=4,on=.4,seed=1):
    def f():
        rn=random.Random(seed);box(0,-.004,-.012,w+.03,.016,h+.024,'gun',.003)
        for i in range(n):q=w/n;box(-w/2+q*(i+.5),-.013,0,q*.84,.006,h,'lit' if rn.random()<on else 'glass',0)
    at(f,x,y,z,side)
def mandoor(x,y,z,side='f'):at(lambda:(box(0,0,0,.1,.03,.19,'gun',.004),box(0,-.014,0,.075,.012,.17,'b2',.003),box(.024,-.022,.08,.01,.008,.01,'steel',0),box(0,-.03,.19,.12,.06,.012,'b2',.003),box(0,-.022,.205,.03,.012,.012,'lit',0),box(0,-.05,0,.14,.08,.025,'conc2',.004)),x,y,z,side)
def ac(x,y,z,s=.13,rz=0):at(lambda:(box(0,0,0,s,s*.8,s*.55,'b2',.006),cyl(0,0,s*.55,s*.3,.012,'z','gun',16),cyl(0,0,s*.56,s*.24,.012,'z','dark',16),[box(0,-s*.405,s*.1+i*.014,s*.8,.006,.006,'gun',0) for i in range(4)]),x,y,z,'f',rz)
def vent(x,y,z,r=.04,h=.1):cyl(x,y,z,r,h,'z','gun',14);cyl(x,y,z+h,r*1.4,.02,'z','b2',14,r2=r*.7)
def pipe(P,r=.022,m='steel'):
    tube(P,r,m,3)
    for a,b in zip(P,P[1:]):
        q=[(i+j)/2 for i,j in zip(a,b)];ax='x' if abs(a[0]-b[0])>.05 else 'y' if abs(a[1]-b[1])>.05 else 'z'
        if math.dist(a,b)>.14:cyl(*q,r*1.45,.02,ax,'gun',12,cx=True)
    for p in P[1:-1]:ball(*p,r*1.2,m,seg=10)
def stack(x,y,z,r,h,m='w',team=True,glow=False):
    cyl(x,y,z,r,h,'z',mt(m),24,r2=r*.8);cyl(x,y,z,r*1.18,.05,'z','b2',24);cyl(x,y,z+h-.02,r*.92,.04,'z','gun',24);cyl(x,y,z+h+.018,r*.66,.006,'z','hot' if glow else 'dark',20,bev=0)
    if team:cyl(x,y,z+h*.72,r*.875,h*.1,'z','team',24)
    for q in(.35,.55):cyl(x,y,z+h*q,r*(1-.2*q)+.006,.012,'z','gun',24)
    ladder(x+r*.95,y-.0,z,h*.95)
def ladder(x,y,z,h):[tube([(x+.012,y+s*.02,z),(x+.004-.0,y+s*.02,z+h)],.003,'steel',1) for s in(-1,1)];[tube([(x+.01,y-.02,z+i*.03),(x+.01,y+.02,z+i*.03)],.0025,'steel',1) for i in range(1,int(h/.03))]
def tank_(x,y,z,r,h,m='b',team=True):
    cyl(x,y,z,r,h,'z',m,26);ball(x,y,z+h,r,m,(1,1,.4),26,True);cyl(x,y,z-.0,r*1.1,.03,'z','b2',26);[cyl(x,y,z+h*q,r*1.015,.012,'z','gun',26) for q in(.3,.62,.97)]
    if team:cyl(x,y,z+h*.74,r*1.012,h*.14,'z','team',26)
    cyl(x,y,z+h+r*.38,r*.2,.02,'z','gun',12);ladder(x+r,y,z,h)
def rail(P,z,h=.06,m='steel'):
    tube([(x,y,z+h) for x,y in P],.0045,m,1);tube([(x,y,z+h*.5) for x,y in P],.003,m,1)
    for a,b in zip(P,P[1:]):
        n=max(1,int(math.dist(a,b)/.1))
        for i in range(n+1):t=i/n;x=a[0]+(b[0]-a[0])*t;y=a[1]+(b[1]-a[1])*t;tube([(x,y,z),(x,y,z+h)],.004,m,1)
def butt(x,y,z,h,d=.14,w=.07,side='f',m='r'):at(lambda:prof([(0,0),(-d,0),(-d*.75,h*.35),(-d*.15,h),(0,h)],-w/2,w/2,mt(m),.007),x,y,z,side,90 if side=='f' else 90)
def lattice(x,y,z,h,w,n=5,m='steel',t=.6):
    q=lambda k:w/2*(1-(1-t)*k)
    for sx in(-1,1):
        for sy in(-1,1):tube([(x+sx*q(0),y+sy*q(0),z),(x+sx*q(1),y+sy*q(1),z+h)],.009,m,1)
    for j in range(n):
        a,b=j/n,(j+1)/n
        for sx,sy,ex,ey in((-1,-1,1,-1),(1,-1,1,1),(1,1,-1,1),(-1,1,-1,-1)):tube([(x+sx*q(a),y+sy*q(a),z+h*a),(x+ex*q(b),y+ey*q(b),z+h*b)],.0045,m,1);tube([(x+sx*q(b),y+sy*q(b),z+h*b),(x+ex*q(b),y+ey*q(b),z+h*b)],.0045,m,1)
def beacon(x,y,z,h=.0,m='red'):
    if h:tube([(x,y,z),(x,y,z+h)],.005,'gun',1)
    cyl(x,y,z+h,.014,.012,'z','gun',10);ball(x,y,z+h+.018,.013,m,seg=10)
def drum(x,y,z=0,m='b2'):cyl(x,y,z,.034,.085,'z',m,16);[cyl(x,y,z+q,.036,.006,'z','gun',16) for q in(.025,.055)]
def bag(x,y,z,rz,s=1):o=ball(0,0,0,.05*s,'sand',(1,.55,.42),10);o.data.transform(Matrix.Translation((x,y,z+.02*s))@Matrix.Rotation(rz,4,'Z'))
def bags(x,y,r,a0=0,a1=360,rows=2,s=1):
    if BARE[0]:return
    n=int(math.radians(a1-a0)*r/(.085*s))
    for j in range(rows):
        for i in range(n):a=math.radians(a0+(a1-a0)*(i+.5*(j%2))/n);bag(x+math.cos(a)*r,y+math.sin(a)*r,j*.036*s,a+math.pi/2,s)
def horn(x,y,z,h,lx=0,ly=0,r=.05,m='gun'):
    P=[];n=6
    for i in range(n+1):t=i/n;P.append((x+lx*t*t,y+ly*t*t,z+h*t))
    for i in range(n):
        a,b=Vector(P[i]),Vector(P[i+1]);d=(b-a);o=cyl(0,0,0,r*(1-i/n)+.002,d.length*1.05,'z',m,10,r2=r*(1-(i+1)/n)+.002,bev=0);o.data.transform(Matrix.Translation(a)@d.to_track_quat('Z','Y').to_matrix().to_4x4())
def apron(w,h,m=.1,z=.006,mat_='fl'):
    """Fundament: Betonfläche, deren Rand unregelmäßig in den Boden ausläuft (Alpha)"""
    if BARE[0]:return
    k='apr%s_%s'%(w,h)
    if k not in kit.MATS:
        kit.MATS['fl']=None;del kit.MATS['fl'];b=kit.paint(k,**DEF[mat_]);nt=b.node_tree;L=nt.links;kit.MATS[k]=b;tc=nt.nodes.new('ShaderNodeTexCoord');s=nt.nodes.new('ShaderNodeSeparateXYZ');L.new(tc.outputs['Object'],s.inputs[0])
        def M(op,a,c=None):
            n=nt.nodes.new('ShaderNodeMath');n.operation=op
            for i,v in enumerate((a,c)):
                if v is None:continue
                if isinstance(v,(int,float)):n.inputs[i].default_value=v
                else:L.new(v,n.inputs[i])
            return n.outputs[0]
        d=M('MINIMUM',M('SUBTRACT',w/2+m,M('ABSOLUTE',s.outputs[0])),M('SUBTRACT',h/2+m,M('ABSOLUTE',s.outputs[1])));no=nt.nodes.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=3.4;no.inputs['Detail'].default_value=8;no.inputs['Roughness'].default_value=.68
        L.new(tc.outputs['Object'],no.inputs['Vector']);a=M('MULTIPLY',M('SUBTRACT',M('ADD',d,M('MULTIPLY',M('SUBTRACT',no.outputs[0],.5),1.0)),.1),5.5);cl=nt.nodes.new('ShaderNodeClamp');L.new(a,cl.inputs[0]);L.new(cl.outputs[0],nt.nodes['Principled BSDF'].inputs['Alpha'])
    a,b=w/2+m,h/2+m;return mesh([(-a,-b,z),(a,-b,z),(a,b,z),(-a,b,z)],[(0,1,2,3)],k,0)
def lines(P,m='crane',z=.0215):
    for x,y,sx,sy in P:box(x,y,z,sx,sy,.0015,m,0)
def fence(P,h=.13):
    for a,b in zip(P,P[1:]):
        n=max(1,int(math.dist(a,b)/.16))
        for i in range(n+1):t=i/n;x=a[0]+(b[0]-a[0])*t;y=a[1]+(b[1]-a[1])*t;tube([(x,y,0),(x,y,h)],.006,'steel',1)
        for q in(.35,.65,.95):tube([(a[0],a[1],h*q),(b[0],b[1],h*q)],.003,'gun',1)
def ease(t,a=0,b=1):t=max(0,min(1,(t-a)/(b-a)));return t*t*(3-2*t)
TAG=[]
def mark(t):TAG.append((len(kit.CUR),t))
def slats(x,y,z,w,h,o,m,n=8):
    """Rolltor: Lamellen fahren nach oben in den Sturz"""
    for i in range(n):
        q=(i+.0)*h/n+o*h
        if q+h/n<=h*1.001:box(x,y,z+q,w,.02,h/n-.006,m,.003)
    q=o*h
    if o<.99:box(x,y-.006,z+q,w,.024,.035,'haz',0)
def hall(x,yf,z,w,d,h,ow,oh,m='w',dm='b2'):
    """Hohle Halle mit offener Vorderseite (-y); gibt die Zeichenfunktion des Rolltors zurück"""
    p=(w-ow)/2;wand(x+w/2,yf+d/2,z,'r',d,h,1);wand(x,yf,z+oh+.05,'f',w,h-oh-.05,1)
    both(lambda s:bx(x+s*(ow/2+p/2),yf+d/2,z,p,d,h,m,.01));bx(x,yf+d-.04,z,ow+.02,.08,h,m,0);bx(x,yf+d/2,z+oh,ow+.02,d,h-oh,m,0);box(x,yf+d/2,z,ow,d-.02,.006,'conc2',0)
    both(lambda s:[box(x+s*(ow/2-.004),yf+.14+i*.24,z+oh*.72,.008,.12,.03,'lit',0) for i in range(int((d-.2)/.24))]);box(x,yf+d-.085,z+oh*.6,ow*.6,.006,.05,'amb',0);both(lambda s:box(x+s*(ow/2-.05),yf+d/2-.05,z+.006,.03,d-.1,.003,'crane',0))
    both(lambda s:(box(x+s*(ow/2+.03),yf-.02,z,.06,.06,oh+.02,'gun',.005),box(x+s*(ow/2+.03),yf-.052,z,.056,.004,.16,'haz',0),box(x+s*(ow/2+.03),yf-.055,z+oh-.03,.03,.012,.03,'red',0)));box(x,yf-.03,z+oh,ow+.14,.08,.05,'gun',.006)
    return lambda o:slats(x,yf+.012,z+.004,ow,oh-.004,o,dm)
def teamroof(x,y,z,sx,sy):bx(x,y,z,sx,sy,.012,'team',.003);bx(x,y,z,sx*1.06,sy*1.06,.006,'gun',.002)
def dish(x,y,z,r,el=38,m='b'):
    """Parabolschüssel, blickt nach +x"""
    v=[];f=[];n=28;k=6
    for i in range(k+1):
        q=r*i/k;h=q*q/(r*2.2)
        for j in range(n):a=2*math.pi*j/n;v.append((h,math.cos(a)*q,math.sin(a)*q))
    for i in range(k):
        for j in range(n):f.append((i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j))
    M=Matrix.Translation((x,y,z))@Matrix.Rotation(-math.radians(el),4,'Y')
    def g():
        o=mesh(v,f,m,0,1,True);so=o.modifiers.new('s','SOLIDIFY');so.thickness=.014;tube([(r*.455+.0,math.cos(j*2*math.pi/28)*r,math.sin(j*2*math.pi/28)*r) for j in range(28)],.012,'team',1,True)
        for j in range(8):a=j*math.pi/4;tube([(r*.03-.014,math.cos(a)*r*.2,math.sin(a)*r*.2),(r*.45-.014,math.cos(a)*r*.97,math.sin(a)*r*.97)],.006,'b2',1)
        for j in range(3):a=j*2.094+.5;tube([(r*.3,math.cos(a)*r*.8,math.sin(a)*r*.8),(r*.95,0,0)],.006,'steel',1)
        cyl(r*.88,0,0,.03,.08,'x','gun',12);cyl(-.1,0,0,.06,.12,'x','b2',16)
    xf(g,M)
# ================================================================ Basisgebäude
@bau(3,3)
def hq(T,A):
    TAG.clear();mark('ap');apron(3,3);g=G()
    if not g:
        mark('base');vol(-.25,.3,0,2.2,2.0,.12,'conc2',.98)
        mark('t1');vol(-.3,.35,.1,1.9,1.7,.5,'w',.88);rim(-.3,.35,.6,1.66,1.5);[butt(x,-.5,.1,.42,.16,.09,'f') for x in(-1.05,-.55,.1,.45)];[butt(.62,y,.1,.42,.16,.09,'r') for y in(-.2,.35,.9)];door(-.23,-.5,.1,.42,.34);win(.633,.07,.32,.3,.07,'r',4,.5);win(.633,.63,.32,.3,.07,'r',4,.3,5);mandoor(.66,-.42,.1,'r')
        teamroof(.25,-.05,.602,.34,.5);both(lambda s:ac(.28,.62+s*.17,.6,.15));vent(-.98,-.2,.6);vent(-.85,-.2,.6,.03,.14);pipe([(-1.0,.9,.62),(-1.0,.9,1.02),(-.8,.9,1.02)]);dish(-.98,.98,.72,.14,40)
        mark('t2');vol(-.45,.5,.6,1.1,1.0,.36,'w',.86);rim(-.45,.5,.96,.94,.86)
        mark('t3');vol(-.55,.6,.96,.6,.56,.2,'b2',.95);win(-.55,.315,1.0,.46,.1,'f',6,.6);win(-.262,.6,1.0,.42,.1,'r',5,.6,3);vol(-.55,.6,1.16,.68,.64,.05,'w',.9);teamroof(-.55,.6,1.21,.34,.34);ant(-.75,.8,1.2,.55);ant(-.35,.8,1.2,.4);beacon(-.55,.6,1.22,.1)
        mark('kr');lattice(1.1,.95,0,1.15,.24,7,'crane',.9);vol(1.1,.95,0,.36,.36,.06,'conc2')
        mark('pr');box(-.23,-.78,.0,.5,.5,.05,'conc2',.01);[crate(.95+.2*(i%2),-.95+.18*(i//2),.02+.0*i,.16,.13,.1,'b' if i%2 else 'b2') for i in range(4)];crate(.97,-.93,.12,.16,.13,.1,'canv');[box(1.2,.05+i*.07,.02+.0*i,.34,.05,.04,'steel',.004) for i in range(4)];[drum(-1.3+.08*i,-.75-.04*(i%2),.02) for i in range(4)]
        T_(T);box(1.1,.95,1.15,.28,.28,.1,'b2',.01);box(1.1,1.12,1.2,.12,.12,.12,'b',.01);tube([(1.06,.5,1.3),(1.06,2.4,1.3)],.012,'crane');tube([(1.14,.5,1.3),(1.14,2.4,1.3)],.012,'crane');tube([(1.1,.55,1.41),(1.1,2.25,1.41),(1.1,2.4,1.31)],.01,'crane');[tube([(1.06,.55+i*.1,1.3),(1.1,.6+i*.1,1.41),(1.14,.65+i*.1,1.3)],.005,'crane',1) for i in range(18)];box(1.1,.55,1.2,.16,.18,.12,'conc2',.01);tube([(1.1,2.0,1.3),(1.1,2.0,.8)],.004,'dark',1);box(1.1,2.0,.72,.2,.14,.08,'steel',.01);return dict(piv=(1.1,.95),lift=1.2)
    mark('base');vol(-.1,.15,0,2.5,2.3,.14,'conc2',.98)
    mark('t1');vol(-.1,.2,.12,2.2,2.0,.45,'w',.78);door(-.1,-.68,.12,.44,.36,'f','rust');both(lambda s:(horn(-.1+s*.42,-.86,.1,.75,0,.22,.075),box(-.1+s*.42,-.86,.05,.2,.2,.12,'b2',.012),box(-.1+s*.42,-.965,.17,.1,.012,.16,'team',.002)))
    for x,y,lx,ly in((-1.05,1.1,.25,-.25),(.85,1.1,-.25,-.25),(.85,-.7,-.25,.25),(-1.05,-.7,.25,.25)):horn(x,y,.3,1.15,lx,ly,.09,'gun');bx(x,y,.12,.24,.24,.26,'r',.014)
    both(lambda s:teamroof(-.1+s*.82,.2,.555,.1,.9));stack(-.95,.35,.3,.12,1.0,'w',True,True);stack(.72,1.12,.1,.1,1.0,'w',True,True);pipe([(.98,-.2,.1),(.98,-.2,.5),(.7,-.2,.62)],.035,'rust');pipe([(.98,.1,.1),(.98,.1,.5),(.7,.1,.62)],.035,'rust');mandoor(1.0,.72,.13,'r')
    mark('t2');vol(-.1,.25,.55,1.55,1.4,.4,'r',.72);[xf(lambda:grille(0,0,0,.24,.16,5,glow='hot'),Matrix.Translation(p)@Matrix.Rotation(math.radians(r),4,ax)) for p,r,ax in(((-.45,-.4,.76),62,'X'),((.25,-.4,.76),62,'X'),((.62,.0,.76),58,'Y'),((.62,.55,.76),58,'Y'))]
    mark('t3');vol(-.1,.3,.93,.98,.9,.42,'w',.6);teamroof(-.1,.3,1.35,.4,.36);ant(-.25,.45,1.35,.6);ant(.05,.45,1.35,.45);beacon(-.1,.3,1.36,.14)
    mark('pr');box(-.1,-.98,0,.6,.5,.05,'conc2',.01);[drum(1.2+.08*(i%2),-1.05+.08*i,.02,'rust') for i in range(4)];[crate(-1.15+.2*i,-1.2,.02,.16,.13,.1,'b2') for i in range(2)]
@bau(2,2)
def pow(T,A):
    apron(2,2)
    if not G():
        vol(-.32,.1,0,1.1,1.3,.1,'conc2',.98);cyl(-.35,.2,.08,.46,.34,'z','Aw',32,r2=.42);cyl(-.35,.2,.42,.45,.04,'z','Ar',32);cyl(-.35,.2,.46,.3,.16,'z','b2',28);[box(-.35+math.cos(a*math.pi/4)*.4,.2+math.sin(a*math.pi/4)*.4,.1,.1,.12,.42,'b2',.01,(0,0,a*45)) for a in range(8)]
        cyl(-.35,.2,.6,.24,.02,'z','cy',28);ball(-.35,.2,.6,.22,'glass',(1,1,.7),28,True);[tube([(-.35+math.cos(a)*.25,.2+math.sin(a)*.25,.6),(-.35+math.cos(a)*.15,.2+math.sin(a)*.15,.76),(-.35,.2,.78)],.014,'steel') for a in(.5,1.55,2.6,3.64,4.7,5.75)];tube([(-.35+math.cos(a*math.pi/16)*.452,.2+math.sin(a*math.pi/16)*.452,.36) for a in range(32)],.016,'team',2,True)
        for x,y in((.62,.55),(.62,.02)):
            P=[(.24,0),(.2,.2),(.165,.42),(.17,.62),(.19,.72)]
            for (a,h0),(b,h1) in zip(P,P[1:]):cyl(x,y,.06+h0,a,h1-h0,'z','Aw',28,r2=b,bev=0)
            cyl(x,y,.02,.27,.06,'z','conc2',28);cyl(x,y,.765,.2,.025,'z','b2',28);cyl(x,y,.785,.165,.006,'z','dark',24);cyl(x,y,.5,.171,.07,'z','team',28);[cyl(x+math.cos(a*math.pi/6)*.235,y+math.sin(a*math.pi/6)*.235,.03,.012,.1,'z','gun',6) for a in range(12)]
        pipe([(.05,.45,.2),(.4,.45,.2)],.045);pipe([(.05,.1,.2),(.4,.1,.2)],.045)
        vol(-.15,-.65,0,.7,.36,.3,'w',.96);rim(-.15,-.65,.3,.68,.35,.03,.03);win(-.25,-.835,.14,.3,.07,'f',4,.6);mandoor(.08,-.835,.02);ac(-.32,-.65,.3,.13);ac(-.12,-.65,.3,.13);teamroof(.08,-.65,.3,.12,.22)
        for i in range(3):   # Transformatoren
            x=.42+i*.2;box(x,-.6,.02,.13,.2,.17,'b2',.008);[box(x,-.71+j*.0,.04,.12,.02,.13,'gun',.002) for j in range(1)];[cyl(x,-.66+j*.06,.19,.012,.06,'z','conc',8) for j in range(3)];tube([(x,-.66,.25),(x,-.54,.25),(x,-.3,.3)],.003,'dark',1)
        fence([(.3,-.85),(.95,-.85),(.95,-.4)],.12);beacon(.62,.55,.79,.08);beacon(.62,.02,.79,.08)
    else:
        vol(-.1,.12,0,1.5,1.4,.1,'conc2',.98);vol(-.25,.15,.08,1.1,1.1,.42,'w',.82);vol(-.25,.2,.5,.7,.7,.2,'r',.75);
        for x,y,h in((-.5,.45,.75),(-.02,.45,.9),(.6,.55,1.0)):stack(x,y,.35 if x<.3 else .02,.13,h,'w',True,True)
        [xf(lambda:grille(0,0,0,.26,.2,6,glow='hot'),Matrix.Translation((x,-.375,.27))@Matrix.Rotation(math.radians(76),4,'X')) for x in(-.5,-.02)];xf(lambda:grille(0,0,0,.2,.3,6,glow='hot'),Matrix.Translation((.265,.1,.27))@Matrix.Rotation(math.radians(76),4,'Y'))
        both(lambda s:horn(-.25+s*.52,-.36,.1,.62,-s*.1,.15,.055));cyl(.62,-.05,.02,.2,.34,'z','Gr',26);ball(.62,-.05,.36,.2,'Gr',(1,1,.5),26,True);cyl(.62,-.05,.2,.204,.06,'z','team',26);pipe([(.3,.1,.42),(.62,.1,.52),(.62,-.0,.52)],.035,'rust');pipe([(.62,.35,.2),(.62,.12,.2)],.045,'rust');teamroof(-.25,.2,.7,.3,.3)
        vol(.45,-.65,0,.7,.36,.24,'w',.9);mandoor(.6,-.825,.02);win(.3,-.83,.12,.2,.05,'f',3,.4);ac(.35,-.65,.24);[drum(-.7+i*.08,-.75,.02,'rust') for i in range(4)];ant(-.25,.2,.7,.4)
def splitter(x,y,z,n,r,h,seed=1):
    """Kristallhaufen"""
    rn=random.Random(seed)
    for i in range(n):
        q=rn.random()*6.28;d=math.sqrt(rn.random())*r;M=Matrix.Rotation(rn.uniform(-.7,.7),4,'X')@Matrix.Rotation(rn.uniform(-.7,.7),4,'Y');cyl(x+math.cos(q)*d,y+math.sin(q)*d,z,.026+rn.random()*.016,h*(.6+rn.random()*.7),M,'cry',5,r2=.008,bev=0)
def greifer(x,y,z,zb,o,voll):
    """Laufkatze mit Mehrschalengreifer: o = Öffnung 0..1, voll = trägt Kristalle"""
    box(x,y,zb-.02,.2,.3,.07,'crane',.008);box(x,y,zb+.05,.12,.16,.06,'gun',.006);both(lambda s:cyl(x+s*.07,y,zb+.03,.03,.34,'y','gun',12,cx=True));box(x+.09,y-.13,zb-.05,.03,.03,.03,'amb',0)
    both(lambda s:tube([(x+s*.035,y,zb),(x+s*.025,y,z+.17)],.007,'gun',1));cyl(x,y,z+.1,.06,.08,'z','crane',14);cyl(x,y,z+.085,.075,.02,'z','gun',14)
    for i in range(6):
        a=i*math.pi/3+.3;c,q=math.cos(a),math.sin(a);R=.115+.07*o;t=.02+.13*o;tube([(x+c*.05,y+q*.05,z+.1),(x+c*R,y+q*R,z+.05),(x+c*(R*.9+t*.2),y+q*(R*.9+t*.2),z-.03),(x+c*t,y+q*t,z-.1+.035*o)],.017,'b2',2)
    if voll:splitter(x,y,z-.045,16,.075,.09,5)
@bau(3,2)
def ref(T,A):
    apron(3,2);g=G();ye=-.34;xh=-.8;zb=1.0
    # Entladebucht vorn offen und ohne Dach: der Sammler steht vollständig sichtbar darin
    box(0,-.17,.0,.96,1.62,.016,'conc2',.006);lines([(-.33,-.2,.022,1.4),(.33,-.2,.022,1.4)],'crane',.0165);[box(q*.18,-.93,.016,.2,.045,.004,'haz',0) for q in(-2,0,2)]
    box(-.5,-.12,0,.1,1.4,.15,'conc2',.012);box(-.5,-.12,.15,.1,1.4,.012,'gun',.002);box(-.5,-.84,.02,.106,.05,.14,'haz',0);box(0,.55,.016,.7,.07,.07,'haz',.01)
    # Leitstand hinter der Bucht
    vol(.02,.78,0,1.24,.36,.62,'w',.97);rim(.02,.78,.62,1.2,.35,.04,.04);teamroof(.02,.78,.622,.6,.2);win(0,.6,.36,.62,.1,'f',7,.8);both(lambda s:box(s*.36,.592,.2,.1,.012,.05,'lit',0));box(0,.592,.27,.62,.008,.03,'amb',0);ac(.45,.8,.64);beacon(-.5,.8,.65,.14)
    # Annahmetrichter mit Förderband zum Mahlwerk
    box(xh,ye,0,.42,.44,.3,'b2',.012);prof([(xh-.24,.46),(xh-.2,.28),(xh+.2,.28),(xh+.24,.46),(xh+.21,.46),(xh+.17,.31),(xh-.17,.31),(xh-.21,.46)],ye-.24,ye+.24,'rust' if g else 'b2',.004);both(lambda s:box(xh,ye+s*.225,.28,.44,.025,.18,'rust' if g else 'b2',.004));box(xh,ye,.31,.38,.42,.02,'dark',0);splitter(xh,ye,.3,34,.17,.1,3);box(xh,ye-.243,.34,.3,.008,.07,'haz',0)
    xf(lambda:(prof([(-.05,.3),(.62,.72),(.62,.78),(-.05,.38)],-.1,.1,'b2',.006),both(lambda s:prof([(-.05,.38),(.62,.78),(.62,.81),(-.05,.41)],s*.085,s*.1,'gun',.002))),Matrix.Translation((-1.12,ye-.02,0))@Matrix.Rotation(math.pi/2,4,'Z'))
    if not g:
        vol(-1.05,.42,0,.76,.96,.52,'w',.9);cyl(-1.05,.5,.52,.27,.36,'z','b',28,r2=.2);cyl(-1.05,.5,.87,.24,.06,'z','b2',28);cyl(-1.05,.5,.63,.262,.06,'z','team',28);teamroof(-1.05,.12,.522,.3,.18);stack(-1.35,.84,.0,.07,1.15);stack(-.75,.86,.0,.06,1.0,'w',False)
        for x,y in((.84,.74),(1.22,.74),(.84,.34),(1.22,.34)):tank_(x,y,.03,.165,.56 if y>.5 else .44)
        pipe([(.5,.72,.4),(.84,.72,.7),(.84,.34,.7)],.03);pipe([(1.22,.34,.56),(1.22,.34,.72),(1.22,.74,.74),(1.22,.74,.69)],.024);pipe([(.68,.12,.1),(1.4,.12,.1),(1.4,.88,.1)],.022)
        vol(1.08,-.55,0,.6,.4,.3,'w',.95);rim(1.08,-.55,.3,.58,.38,.03,.03);win(1.08,-.755,.13,.38,.08,'f',5,.6);mandoor(1.38,-.55,.02,'r');ac(1.08,-.52,.3)
    else:
        vol(-1.05,.42,0,.78,.98,.48,'w',.78);vol(-1.05,.48,.48,.5,.6,.34,'r',.6);teamroof(-1.05,.48,.82,.22,.26);stack(-1.34,.84,.0,.09,1.1,'w',True,True)
        for x,y,h in((.88,.76,1.05),(1.24,.76,.9)):stack(x,y,.02,.14,h,'w',True,True)
        for x in(.88,1.24):cyl(x,.3,.0,.17,.42,'z','Gr',26);ball(x,.3,.42,.17,'Gr',(1,1,.5),26,True);cyl(x,.3,.24,.174,.06,'z','team',26);horn(x,.11,.02,.55,0,.12,.035)
        pipe([(.5,.72,.4),(.88,.7,.6),(.88,.3,.6)],.034,'rust');vol(1.08,-.58,0,.58,.36,.24,'w',.86);mandoor(1.03,-.765,.02);win(1.23,-.765,.12,.14,.05,'f',2,.4)
    # Portalkran: linke Stütze steht hinter dem Sammler, alles übrige liegt im Bild davor
    both(lambda s:tube([(-.52,ye+s*.17,.14),(-.52,ye+s*.1,zb)],.028,'crane' if not g else 'rust',1));box(-.52,ye,.55,.05,.3,.035,'gun',.004)
    [ball(x,y,.03,r,'cry',seg=6) for x,y,r in((-.62,-.66,.03),(-.95,-.66,.025),(-.7,-.7,.022),(-.45,-.92,.02))];[drum(-1.38+i*.08,-.78,.02,'rust' if g else 'b2') for i in range(3)];crate(-1.15,-.8,.02,.17,.13,.1,'b2')
    def kran(k):
        t=(k-1)/24 if k else 0;e=lambda a,b:ease(t,a,b);x=xh+(0-xh)*(e(0,.2)-e(.58,.78));zt=.6;z=zt+.12-(zt+.12-.56)*(e(.2,.34)-e(.44,.58))-.1*(e(.78,.86)-e(.94,1));o=1 if not k else 1-e(.34,.44)+e(.84,.92);voll=.4<t<.88
        c='crane' if not g else 'rust'
        box(.5,-.12,0,.08,1.4,.11,'conc2',.012);box(.5,-.84,.02,.086,.05,.1,'haz',0);[box(.5,-.6+i*.3,.11,.03,.03,.05,'lit',0) for i in range(5)]
        both(lambda s:tube([(.52,ye+s*.17,.1),(.52,ye+s*.1,zb)],.028,c,1));box(.52,ye,.55,.05,.3,.035,'gun',.004)
        both(lambda s:(box(-.24,ye+s*.1,zb,1.66,.035,.07,c,.005),box(-.24,ye+s*.1,zb+.07,1.66,.05,.01,'gun',.002)));[box(q,ye,zb+.01,.04,.24,.05,'gun',.004) for q in(-1.06,.58)];box(.58,ye,zb+.08,.05,.05,.05,'amb',0)
        greifer(x,ye,z,zb-.03,o,voll)
        if .86<t<.98:splitter(xh,ye,.52-(t-.86)*1.0,9,.08,.08,k)
        for i in range(7):
            q=((i+(k/24. if k else 0)*3)/7)%1;yy=ye-.05+q*.6;splitter(-1.12,yy,.4+(yy-ye+.07)*.62,4,.05,.06,i+2 if not k else 9)
    A.append((25,kran))
@bau(2,2)
def bar(T,A):
    apron(2,2);g=G()
    if not g:
        for y,x in((.45,-.1),(-.28,-.1)):
            P=[(math.cos(a*math.pi/10)*.33,math.sin(a*math.pi/10)*.4) for a in range(11)]
            def f():prof([(p,q) for p,q in P],-.66,.66,'Aw',.006);[prof([(math.cos(a*math.pi/10)*.342,math.sin(a*math.pi/10)*.414) for a in range(11)]+[(math.cos(a*math.pi/10)*.32,math.sin(a*math.pi/10)*.39) for a in range(10,-1,-1)],q-.025,q+.025,'Ar',.004) for q in(-.64,-.32,0,.32,.64)];prof([(math.cos(a*math.pi/10)*.337,math.sin(a*math.pi/10)*.408) for a in range(4,8)]+[(math.cos(a*math.pi/10)*.32,math.sin(a*math.pi/10)*.39) for a in range(7,3,-1)],-.28,-.04,'team',.002)
            xf(f,Matrix.Translation((x,y,.02))@Matrix.Rotation(math.pi/2,4,'Z'))
            mandoor(.575,y,.03,'r');box(.57,y,.25,.02,.16,.06,'glass',0);both(lambda s:box(.57,y+s*.2,.13,.02,.08,.07,'lit' if s>0 else 'glass',0))
            vent(x-.3,y,.4,.03,.08);vent(x+.35,y,.4,.03,.08)
        vol(-.1,.085,0,.5,.3,.34,'w',.98);ac(-.1,.085,.34,.14);bags(.78,-.28,.17,-70,70,2);box(.8,.42,.02,.1,.3,.05,'canv',.01)
        ant(-.75,.1,.3,.7);tube([(.86,.86,0),(.86,.86,.62)],.008,'steel');box(.86,.78,.5,.008,.16,.1,'team',.002);[crate(-.8+.19*i,-.82,.02,.16,.12,.09,'b2' if i%2 else 'canv') for i in range(3)]
    else:
        vol(-.1,.15,0,1.45,1.3,.1,'conc2',.98);vol(-.1,.2,.08,1.25,1.1,.38,'w',.8);vol(-.1,.25,.46,.7,.6,.18,'r',.7);teamroof(-.1,.25,.64,.32,.28);door(-.1,-.32,.1,.24,.24,'f','rust',5);both(lambda s:(horn(-.1+s*.22,-.42,.08,.6,0,.14,.045),horn(-.1+s*.55,-.3,.08,.8,-s*.12,.1,.055)))
        [horn(.52,y,.08,.62,-.14,0,.045) for y in(-.1,.25,.6)];win(.5,.08,.24,.2,.04,'r',3,.5);win(.5,.43,.24,.2,.04,'r',3,.5,4);both(lambda s:teamroof(-.1+s*.42,.2,.46,.09,.5));stack(-.62,.62,.1,.06,.75,'w',False,True);bags(-.1,-.62,.3,200,250,2);bags(-.1,-.62,.3,290,340,2)
        vol(.65,-.65,0,.4,.36,.2,'w',.86);[crate(-.8+.19*i,-.82,.02,.16,.12,.09,'b2') for i in range(2)];ant(.1,.45,.63,.5);tube([(.86,.0,0),(.86,.0,.7)],.008,'steel');box(.86,-.08,.56,.008,.16,.12,'team',.002)
@bau(3,2)
def fac(T,A):
    apron(3,2);g=G()
    if not g:
        vol(-.05,.2,0,2.5,1.36,.1,'conc2',.99);D=hall(0,-.4,.08,1.1,1.22,.56,.9,.5);A.append((8,lambda k:D(k/7)));vol(-.87,.22,.08,.66,1.2,.56,'w',.97);vol(.82,.22,.08,.56,1.2,.56,'w',.97);
        # Sägezahndach mit Oberlichtern
        for i in range(4):
            x=-.95+i*.56;prof([(x-.26,.63),(x+.26,.63),(x+.26,.66),(x-.2,.86),(x-.26,.86)],-.34,.8,'Ar',.006);prof([(x-.262,.68),(x-.262,.83),(x-.268,.83),(x-.268,.68)],-.3,.76,'glass',0);[box(x+.045,yy,.757,.34,.2,.008,'team' if j==2 or j==1 and i in(1,2) else mt('w') if (i*2+j)%3 else 'b2',.003,(0,23.5,0)) for j,yy in enumerate((-.2,.04,.28,.52,.71))];box(x-.23,.23,.86,.07,1.16,.02,'b2',.004);[(cyl(x-.23,yy,.88,.035,.04,'z','gun',12),cyl(x-.23,yy,.92,.05,.012,'z','b2',12)) for yy in((-.1,.5) if i%2 else (.2,))]
        bx(0,-.47,.64,1.1,.18,.05,'r',.01);box(0,-.563,.648,.6,.006,.036,'team',0);both(lambda s:(butt(s*.62,-.37,.08,.5,.15,.1),win(s*.9,-.39,.34,.34,.09,'f',4,.5,3+s),butt(s*1.14,-.37,.08,.5,.15,.08)))
        [butt(1.1,y,.08,.5,.15,.08,'r') for y in(-.2,.25,.7)];win(1.09,.03,.36,.24,.09,'r',3,.5);win(1.09,.48,.36,.24,.09,'r',3,.2,8);mandoor(1.12,-.28,.06,'r')
        for s in(-1,1):tube([(s*.56,-.4,.74),(s*.56,-.94,.74)],.02,'crane')   # Kranbahn
        box(0,-.88,.74,1.22,.06,.05,'crane',.008);box(.3,-.88,.69,.12,.09,.06,'gun',.006);both(lambda s:tube([(s*.56,-.94,0),(s*.56,-.94,.74)],.02,'crane'))
        [crate(1.3,-.55+.2*i,.02,.14,.16,.1,'b2' if i%2 else 'b') for i in range(3)];[drum(-1.32,-.6+.09*i,.02) for i in range(3)];stack(-1.3,.6,.0,.07,.95,'w');beacon(-.56,-.94,.75,.03,'amb');beacon(.56,-.94,.75,.03,'amb')
    else:
        vol(-.05,.2,0,2.6,1.4,.1,'conc2',.99);D=hall(0,-.46,.08,1.1,1.2,.58,.9,.5,'w','rust');A.append((8,lambda k:D(k/7)));vol(-.87,.22,.08,.72,1.24,.5,'w',.8,ty=.8);vol(.82,.22,.08,.62,1.24,.5,'w',.8,ty=.8);vol(-.0,.2,.66,1.06,.9,.22,'r',.8,ty=.6);teamroof(0,.2,.88,.6,.26);both(lambda s:(horn(s*.6,-.58,.05,1.05,-s*.14,.3,.08),bx(s*.6,-.58,.0,.2,.2,.16,'r',.012),box(s*.6,-.685,.05,.1,.01,.1,'team',0)))
        [xf(lambda:grille(0,0,0,.26,.18,6,glow='hot'),Matrix.Translation((x,-.33,.3))@Matrix.Rotation(math.radians(72),4,'X')) for x in(-.88,.86)];[horn(1.12,y,.06,.8,-.22,0,.055) for y in(-.2,.3,.75)];both(lambda s:teamroof(-.02+s*.84,.22,.585,.16,.6));stack(-.95,.62,.4,.11,.8,'w',True,True);stack(-.62,.68,.4,.09,.7,'w',False,True);stack(.75,.66,.4,.1,.85,'w',True,True)
        pipe([(1.3,-.5,.03),(1.3,-.5,.3),(1.0,-.1,.4)],.035,'rust');[drum(-1.32+.08*(i%2),-.7+.08*i,.02,'rust') for i in range(4)];crate(1.28,-.75,.02,.16,.14,.1,'b2')
@bau(2,2)
def rad(T,A):
    apron(2,2);g=G()
    if not g:
        vol(-.05,.1,0,1.4,1.3,.1,'conc2',.98);vol(-.1,.12,.08,1.2,1.1,.42,'w',.94);rim(-.1,.12,.5,1.13,1.04);win(-.1,-.44,.28,.7,.1,'f',7,.6);win(.49,.2,.28,.6,.1,'r',6,.5,2);mandoor(.36,-.44,.08);teamroof(-.45,-.18,.503,.3,.3);ac(.3,-.2,.5);ac(.3,.0,.5,.12);[butt(x,-.43,.08,.4,.12,.07) for x in(-.62,.2)]
        cyl(-.1,.25,.5,.2,.18,'z','Aw',24,r2=.15);cyl(-.1,.25,.66,.17,.04,'z','gun',24);box(.62,-.62,0,.4,.4,.2,'Aw',.012);dish(.62,-.6,.34,.13,50);lattice(-.75,.75,0,1.0,.14,7,'steel',.5);beacon(-.75,.75,1.0,.05);[cyl(-.75+.05,.75-.05,.6+i*.14,.035,.03,'x','white',12) for i in range(2)]
    else:
        vol(-.05,.1,0,1.4,1.3,.1,'conc2',.98);vol(-.1,.12,.08,1.2,1.1,.4,'w',.78);vol(-.1,.2,.48,.6,.6,.2,'r',.7);both(lambda s:horn(-.1+s*.5,-.38,.08,.85,-s*.1,.14,.055));xf(lambda:grille(0,0,0,.34,.14,6,glow='hot'),Matrix.Translation((-.1,-.375,.27))@Matrix.Rotation(math.radians(74),4,'X'));win(.46,.1,.25,.4,.05,'r',5,.5);teamroof(.27,.1,.48,.12,.5);teamroof(-.47,.1,.48,.12,.5);cyl(-.1,.25,.66,.15,.06,'z','gun',24)
        horn(.7,.75,0,1.1,-.1,-.1,.07);horn(-.78,.78,0,1.1,.1,-.1,.07);vol(.6,-.65,0,.42,.36,.2,'w',.84);mandoor(.6,-.83,.02);[drum(-.7+i*.08,-.75,.02,'rust') for i in range(3)];beacon(.6,.65,1.12,.02)
    T_(T);z=.7;cyl(-.1,.25,z,.1,.1,'z','b2',20);both(lambda s:prof([(-.16,z+.06),(-.02,z+.06),(.0,z+.36),(-.1,z+.36)],.25+s*.1-.015,.25+s*.1+.015,'b',.005));dish(-.06,.25,z+.36,.42,32,'b' if not g else 'G2');box(-.27,.25,z+.22,.14,.16,.14,'conc2',.01);return dict(piv=(-.1,.25))
@bau(2,2)
def rep(T,A):
    apron(2,2);g=G();plan([(.92,-.6),(.6,-.92),(-.6,-.92),(-.92,-.6),(-.92,.6),(-.6,.92),(.6,.92),(.92,.6)],0,.05,'fl',top=.97,mirror=False);box(0,0,.05,1.02,1.02,.012,'b2',.004);[box(-.42+i*.12,0,.06,.03,.94,.012,'gun',.002) for i in range(8)];cyl(0,0,.066,.24,.012,'z','gun',32);cyl(0,0,.074,.19,.008,'z','b2',32);lines([(0,-.56,1.1,.04),(0,.56,1.1,.04),(-.56,0,.04,1.1),(.56,0,.04,1.1)],'haz',.052)
    ar='crane' if not g else 'rust'
    for sx,sy in((-1,1),(1,1),(-1,-1)):
        x,y=sx*.76,sy*.76
        if not g:vol(x,y,.04,.3,.3,.26,'w',.84);box(x,y,.3,.2,.2,.03,'team',.004)
        else:vol(x,y,.04,.32,.32,.24,'w',.7);horn(x+sx*.1,y+sy*.1,.05,.5,-sx*.06,-sy*.06,.04);box(x,y,.28,.16,.16,.03,'team',.004)
    def arms(k):
        for n,(sx,sy) in enumerate(((-1,1),(1,1),(-1,-1))):
            p=2*math.pi*k/12+n*2.1;on=0 if k==0 else 1;yaw=math.atan2(-sy,-sx)+on*.45*math.sin(p);r1,r2=.12+on*.05*math.sin(p*2),.5+on*.1*math.cos(p)
            def f():
                cyl(0,0,.3,.06,.08,'z','gun',16);tube([(0,0,.36),(r1,0,.64)],.032,ar);ball(r1,0,.64,.045,'gun',seg=12);tube([(r1,0,.64),(r2,0,.52)],.024,ar);ball(r2,0,.52,.034,'gun',seg=12);tube([(r2,0,.52),(r2+.05,0,.34)],.014,'steel');cyl(r2+.05,0,.3,.02,.05,'z','amb' if on else 'gun',10);tube([(.03,.03,.36),(r1+.1,.03,.6)],.012,'steel')
            xf(f,Matrix.Translation((sx*.76,sy*.76,0))@Matrix.Rotation(yaw,4,'Z'))
    A.append((13,arms))
    vol(.76,-.76,.04,.26,.26,.3,'w',.95);win(.76,-.892,.18,.18,.09,'f',2,.9);win(.892,-.76,.18,.18,.09,'r',2,.5);ant(.7,-.7,.34,.3);[drum(-.35+i*.08,.8,.04) for i in range(3)];crate(0,.8,.05,.16,.12,.08,'b2');crate(.25,.8,.05,.16,.12,.08,'canv')
@bau(2,2)
def tec(T,A):
    apron(2,2);g=G()
    if not g:
        vol(-.05,.08,0,1.6,1.5,.1,'conc2',.98);vol(-.05,.08,.08,1.4,1.3,.36,'w',.92);rim(-.05,.08,.44,1.29,1.2);cyl(-.05,.12,.44,.45,.1,'z','Ar',32);tube([(-.05+math.cos(a*math.pi/16)*.44,.12+math.sin(a*math.pi/16)*.44,.55) for a in range(32)],.02,'team',2,True);ball(-.05,.12,.52,.4,'glass',(1,1,.85),32,True)
        for a in range(8):tube([(-.05+math.cos(a*math.pi/4)*math.cos(b*.157)*.405,.12+math.sin(a*math.pi/4)*math.cos(b*.157)*.405,.52+math.sin(b*.157)*.344) for b in range(11)],.01,'steel',1)
        for b in(3,6):r=math.cos(b*.157)*.406;tube([(-.05+math.cos(a*math.pi/14)*r,.12+math.sin(a*math.pi/14)*r,.52+math.sin(b*.157)*.345) for a in range(28)],.008,'steel',1,True)
        cyl(-.05,.12,.86,.05,.05,'z','gun',14);ant(-.05,.12,.9,.4);both(lambda s:(vol(-.05+s*.66,-.52,.04,.24,.24,.62,'w',.85),cyl(-.05+s*.66,-.52,.66,.07,.1,'z','cy',18),cyl(-.05+s*.66,-.52,.76,.09,.03,'z','b2',18)));vol(.61,.72,.04,.24,.24,.62,'w',.85);cyl(.61,.72,.66,.07,.1,'z','cy',18);cyl(.61,.72,.76,.09,.03,'z','b2',18)
        door(-.05,-.57,.09,.3,.24,'f','b2',5);win(-.4,-.565,.24,.22,.08,'f',3,.7);win(.3,-.565,.24,.22,.08,'f',3,.7,3);win(.63,.1,.24,.6,.09,'r',7,.6,6);[ac(-.6,.55-.18*i,.44,.12) for i in range(2)]
    else:
        vol(-.05,.08,0,1.6,1.5,.1,'conc2',.98);vol(-.05,.1,.08,1.4,1.3,.34,'w',.76);[horn(-.05+math.cos(a)*.66,.1+math.sin(a)*.62,.06,1.15,-math.cos(a)*.42,-math.sin(a)*.4,.075) for a in(.785,2.356,3.927,5.498)];cyl(-.05,.1,.42,.34,.16,'z','Gr',28,r2=.26);cyl(-.05,.1,.58,.24,.02,'z','hot',24);ball(-.05,.1,.78,.15,'cry',seg=8);cyl(-.05,.1,1.05,.1,.1,'z','gun',18,r2=.04);tube([(-.05+math.cos(a*math.pi/14)*.26,.1+math.sin(a*math.pi/14)*.26,.78) for a in range(28)],.02,'gun',2,True);tube([(-.05+math.cos(a*math.pi/14)*.32,.1+math.sin(a*math.pi/14)*.32,.5) for a in range(28)],.02,'team',2,True)
        door(-.05,-.5,.09,.28,.22,'f','rust',5);both(lambda s:xf(lambda:grille(0,0,0,.2,.14,5,glow='hot'),Matrix.Translation((-.05+s*.42,-.47,.24))@Matrix.Rotation(math.radians(68),4,'X')));both(lambda s:teamroof(-.05+s*.43,.1,.42,.1,.5));win(.57,.1,.22,.4,.05,'r',5,.4);pipe([(.75,-.5,.02),(.75,-.5,.3),(.5,-.2,.36)],.03,'rust')
@bau(3,2)
def air(T,A):
    apron(3,2);g=G();plan([(1.46,-.96),(1.46,.96),(-1.46,.96),(-1.46,-.96)],0,.04,'deck',mirror=False,bev=.008)
    # Stellplätze wie padSlots: x ±.85, y (Spiel) -.55/.75 -> Blender +.55/-.75
    for x in(-.85,.85):
        for y in(.42,-.52):
            tube([(x+math.cos(a*math.pi/14)*.33,y+math.sin(a*math.pi/14)*.33,.042) for a in range(28)],.009,'white',1,True);[box(x+q,y,.041,.025,.2,.003,'white',0) for q in(-.07,.07)];box(x,y,.041,.14,.025,.003,'white',0);[box(x+a*.3,y+b*.3,.04,.03,.03,.02,'amb',.003) for a in(-1,1) for b in(-1,1)]
    lines([(0,0,.03,1.8),(-1.42,0,.02,1.86),(1.42,0,.02,1.86),(0,-.92,2.84,.02)],'crane',.041);[box(-1.35+i*.27,s*.93,.04,.02,.02,.02,'lit',0) for i in range(11) for s in(-1,1)]
    vol(0,.62,.03,.42,.42,.24,'w',.95);
    if not g:cyl(0,.66,.26,.13,.42,'z','Aw',18,r2=.11);plan([(math.cos(a*math.pi/4+.39)*.17,.66+math.sin(a*math.pi/4+.39)*.17) for a in range(8)],.68,.72,'Ar',mirror=False);plan([(math.cos(a*math.pi/4+.39)*.17,.66+math.sin(a*math.pi/4+.39)*.17) for a in range(8)],.72,.84,'glass',top=[(math.cos(a*math.pi/4+.39)*.21,.66+math.sin(a*math.pi/4+.39)*.21) for a in range(8)],mirror=False,bev=.004);plan([(math.cos(a*math.pi/4+.39)*.23,.66+math.sin(a*math.pi/4+.39)*.23) for a in range(8)],.84,.88,'Aw',mirror=False);cyl(0,.66,.88,.12,.014,'z','team',20);dish(.05,.66,1.0,.09,30);ant(-.08,.7,.88,.35)
    else:vol(0,.66,.26,.3,.3,.42,'w',.7);both(lambda s:horn(s*.17,.56,.05,1.05,-s*.02,.06,.045));vol(0,.66,.66,.34,.34,.12,'glass',1.1,.004);vol(0,.66,.78,.4,.4,.05,'r',.8);teamroof(0,.66,.83,.2,.2);ant(-.05,.7,.84,.4)
    mandoor(0,.405,.04);win(.205,.6,.12,.24,.07,'r',3,.6);beacon(0,.66,.9,.12);[crate(-.12+.0*i,.18-.16*i,.04,.12,.12,.08,'b2' if i%2 else 'canv') for i in range(2)];[drum(.1,.2-.09*i,.04,'red') for i in range(3)];tube([(1.38,-.86,.04),(1.38,-.86,.3)],.007,'steel');cyl(1.38,-.86,.29,.03,.16,Matrix.Rotation(math.radians(70),4,'Y'),'crane',12,r2=.015)
@bau(3,3)
def yard(T,A):
    g=G()
    # Kai: Betonpfeiler + Decks um ein offenes Becken nach vorn
    for x,y,sx,sy in((-1.12,0,.72,2.9),(1.12,0,.72,2.9),(0,1.1,1.6,.7)):box(x,y,-.06,sx,sy,.2,'conc2',.02);box(x,y,.14,sx*.98,sy*.985,.02,'fl',.004)
    [cyl(x,y,-.1,.05,.26,'z','rub',12) for x in(-.74,.74) for y in(-1.2,-.7,-.2,.3)];[lines([(s*.8,-.25,.02,2.2)],'haz',.161) for s in(-1,1)]
    vol(-1.12,.72,.16,.62,1.3,.5,'w',.93 if not g else .8);teamroof(-1.12,.72,.66,.3,.7);door(-1.12,.06,.16,.34,.3,'f','rust' if g else 'b2',5);win(-.805,.9,.42,.5,.09,'r',5,.5);rim(-1.12,.72,.655,.56,1.18,.035,.03) if not g else [horn(-1.4,y,.2,.9,.1,0,.05) for y in(.2,1.2)]
    vol(.25,1.16,.16,.8,.5,.34,'w',.92 if not g else .8);win(.25,.92,.32,.5,.08,'f',5,.6);mandoor(-.05,.93,.16);ac(.1,1.16,.5);ac(.35,1.16,.5)
    # Portalkran über dem Becken
    m='crane' if not g else 'rust'
    for y in(-.62,-.3):
        for s in(-1,1):tube([(s*.86,y,.16),(s*.8,-.46,1.0)],.026,m)
    [tube([(-1.0,y,1.02),(1.35,y,1.02)],.02,m) for y in(-.52,-.4)];[tube([(-1.0,y,1.12),(1.35,y,1.12)],.012,m) for y in(-.46,)];[tube([(-1+i*.12,-.52,1.02),(-.94+i*.12,-.46,1.12),(-.88+i*.12,-.4,1.02)],.007,m,1) for i in range(19)];A.append((10,lambda k:(lambda x,z:(box(x,-.46,.93,.16,.16,.08,'gun',.008),tube([(x,-.46,.93),(x,-.46,z)],.005,'dark',1),box(x,-.46,z-.06,.24,.12,.06,'steel',.005)))(-.35+k*.12,.62 if k<9 else .5)));box(-.62,-.46,.88,.16,.18,.13,'b',.01);win(-.62,-.555,.92,.12,.06,'f',1,0)
    [crate(1.2+.0*i,-.9+.24*i,.16,.22,.17,.12,('b','canv','b2')[i%3]) for i in range(3)];[crate(1.2,-.66,.28,.22,.17,.12,'team')];[drum(-1.3+.09*i,-1.2,.16) for i in range(4)];[box(1.25,.4+.07*i,.16,.3,.05,.04,'steel',.004) for i in range(4)];stack(1.3,1.2,.14,.07,.7,'w');beacon(-.62,-.46,1.13,.04,'amb');[cyl(s*.84,y,.16,.02,.06,'z','gun',10) for s in(-1,1) for y in(-1.3,-.95,.1)]
@bau(2,2)
def sw(T,A):
    apron(2,2);g=G();cyl(0,.05,0,.82,.1,'z','conc2',36);cyl(0,.05,.1,.68,.2,'z',mt('w'),36,r2=.6);tube([(math.cos(a*math.pi/18)*.62,.05+math.sin(a*math.pi/18)*.62,.27) for a in range(36)],.024,'team',2,True);cyl(0,.05,.3,.44,.16,'z',mt('r'),32,r2=.36)
    n=4 if not g else 3
    def bl(q):
        e=ease(q/9);dz=-.42*(1-e)
        for k in range(n):   # Emitterarme klappen auf, der Kern fährt hoch
            def f():
                if not g:prof([(.62,.1),(.74,.1),(.62,.6),(.34,1.12),(.26,1.08),(.46,.56)],-.05,.05,'b',.01);prof([(.665,.3),(.7,.3),(.61,.6),(.37,1.04),(.345,1.02),(.56,.58)],-.056,.056,'b2',.004);box(.3,0,1.04,.1,.06,.12,'cy' if e>.6 else 'b2',.006);box(.58,0,.42,.08,.112,.1,'team',.003)
                else:horn(.68,0,.1,1.35,-.42,0,.1);bx(.68,0,.06,.24,.22,.3,'r',.014);box(.66,0,.34,.1,.12,.1,'team',.004)
            xf(f,Matrix.Translation((0,.05,0))@Matrix.Rotation(k*2*math.pi/n+math.pi/4,4,'Z')@Matrix.Translation((.68,0,.1))@Matrix.Rotation(math.radians(-15+23*e),4,'Y')@Matrix.Translation((-.68,0,-.1)))
        cyl(0,.05,max(.4,.46+dz),.14,.7+dz-max(0,-.06-dz),'z','gun',24,r2=.1)
        for i in range(6):
            z=.52+i*.11+dz
            if z>.44:cyl(0,.05,z,.2-.012*i,.035,'z','steel' if not g else 'rust',28);cyl(0,.05,z+.04,.165-.01*i,.02,'z',('cy' if not g else 'hot') if e>.3+i*.1 else 'gun',24)
        cyl(0,.05,1.16+dz,.12,.1,'z','b2',20,r2=.05);ball(0,.05,1.3+dz,.05,('cy' if not g else 'hot') if e>.9 else 'gun',seg=14)
    A.append((10,bl))
    vol(.72,-.72,0,.36,.34,.26,'w',.92);win(.72,-.895,.12,.22,.07,'f',3,.7);mandoor(.905,-.72,.02,'r');box(-.72,-.72,.0,.34,.26,.2,'b2',.012);ac(-.72,-.72,.2);[pipe([(sx*.72,-.55,.08),(sx*.5,-.4,.12)],.03) for sx in(-1,1)]
@bau(2,2)
def gen(T,A):
    apron(2,2);cyl(0,.05,0,.76,.1,'z','conc2',36);cyl(0,.05,.1,.6,.26,'z',mt('w'),32,r2=.52);tube([(math.cos(a*math.pi/16)*.545,.05+math.sin(a*math.pi/16)*.545,.32) for a in range(32)],.022,'team',2,True);cyl(0,.05,.36,.42,.1,'z',mt('r'),32,r2=.36);ball(0,.05,.5,.32,'cell',(1,1,.9),28,True);[tube([(math.cos(a*math.pi/14)*r,.05+math.sin(a*math.pi/14)*r,z) for a in range(28)],.012,'cy',1,True) for r,z in((.325,.5),(.27,.65),(.15,.75))]
    for a in(.785,2.356,3.927,5.498):x,y=math.cos(a)*.72,.05+math.sin(a)*.72;vol(x,y,0,.2,.2,.2,'r',.85);cyl(x,y,.2,.045,.5,'z','b' if not G() else 'gun',16,r2=.035);[cyl(x,y,.3+i*.1,.062,.02,'z','gun',16) for i in range(4)];ball(x,y,.74,.05,'cy',seg=14);tube([(x,y,.68),(x*.6,y*.6,.62)],.01,'dark',1)
    mandoor(0,-.52,.09);[xf(lambda:grille(0,0,0,.16,.12,4),Matrix.Translation((x,-.49,.24))@Matrix.Rotation(math.radians(80),4,'X')) for x in(-.24,.24)]
@bau(2,2)
def cbat(T,A):
    apron(2,2);g=G();plan([(math.cos(a*math.pi/4+.39)*.92,math.sin(a*math.pi/4+.39)*.92) for a in range(8)],0,.3,mt('w'),top=.86,mirror=False,bev=.02);plan([(math.cos(a*math.pi/4+.39)*.72,math.sin(a*math.pi/4+.39)*.72) for a in range(8)],.3,.36,mt('r'),top=.96,mirror=False);cyl(0,0,.36,.5,.05,'z','gun',36);[box(math.cos(a*math.pi/4+.785)*.76,math.sin(a*math.pi/4+.785)*.76,.1,.02,.3,.12,'team',.004,(0,-28,a*45+45)) for a in(3,5,6,0)]
    mandoor(0,-.87,.02);[drum(-.7+.08*i,-.85,.02) for i in range(2)];crate(.7,-.85,.02,.18,.14,.1,'b2')
    T_(T);plan([(.4,.2),(.28,.34),(-.3,.36),(-.44,.2)],.41,.68,mt('w'),top=[(.24,.16),(.16,.26),(-.28,.28),(-.38,.16)],bev=.018);both(lambda s:(box(-.06,s*.32,.5,.34,.03,.12,'team',.006,(s*-16,0,0)),hatch(-.2,s*.12,.68,.05),smoke(.1,s*.3,.62,s,4)));box(-.44,0,.46,.12,.36,.18,'b2',.012);peri(.0,.0,.68,.05);ant(-.3,.2,.68,.35);both(lambda s:barrel(.24,s*.1,.55,.86,.036,brake=2,el=12));box(.27,0,.46,.14,.36,.18,'b2',.016)
@bau(2,2)
def emp(T,A):
    """EMP-Kanone: Spulengeschütz auf runder Lafette, rundum Kondensatorbänke"""
    g=G();gl='cy' if not g else 'hot';apron(2,2);cyl(0,0,0,.84,.1,'z','conc2',40);cyl(0,0,.1,.62,.2,'z',mt('w'),36,r2=.55);cyl(0,0,.3,.5,.04,'z','gun',36);tube([(math.cos(a*math.pi/18)*.585,math.sin(a*math.pi/18)*.585,.24) for a in range(36)],.024,'team',2,True)
    for k in range(6):   # Kondensatoren mit Leuchtringen, per Kabel an der Lafette
        a=k*math.pi/3+math.pi/6;x,y=math.cos(a)*.74,math.sin(a)*.74
        cyl(x,y,.08,.1,.3,'z','b' if not g else 'gun',20);cyl(x,y,.2,.106,.022,'z',gl,20);cyl(x,y,.3,.106,.022,'z',gl,20);cyl(x,y,.38,.07,.05,'z','steel' if not g else 'rust',18,r2=.04);pipe([(x,y,.42),(x*.82,y*.82,.44),(x*.7,y*.7,.33)],.018,'gun')
        if g:horn(x*1.16,y*1.16,.02,.42,-x*.12,-y*.12,.035)
    vol(.74,-.76,0,.3,.28,.24,'w',.92);win(.74,-.905,.12,.18,.06,'f',3,.7);mandoor(.895,-.76,.02,'r');box(-.76,-.76,0,.26,.2,.16,'b2',.012);ac(-.76,-.76,.16)
    T_(T);cyl(0,0,.34,.36,.06,'z',mt('r'),32);box(-.12,0,.4,.42,.5,.1,'b2',.014)
    both(lambda s:(prof([(-.3,.42),(.22,.42),(.12,.86),(-.16,.86)],s*.2,s*.27,'b',.012),box(-.03,s*.276,.52,.26,.014,.16,'team',.005,(0,0,0)),cyl(-.02,s*.24,.76,.07,.09,'y','gun',18)))
    def rohr():
        cyl(-.34,0,0,.15,.34,'x','b2',26);cyl(-.38,0,0,.11,.05,'x','gun',22);cyl(0,0,0,.075,.92,'x','gun',24)
        for i in range(6):cyl(.04+i*.13,0,0,.165-.011*i,.05,'x','steel' if not g else 'rust',28);cyl(.092+i*.13,0,0,.125-.009*i,.055,'x',gl,24)
        [box(.4,sy*.13,sz*.13-.012,.86,.024,.024,'b',.004) for sy,sz in((1,1),(-1,1),(1,-1),(-1,-1))]
        cyl(.86,0,0,.15,.07,'x','b' if not g else 'gun',26,r2=.17);cyl(.925,0,0,.1,.012,'x',gl,24)
    xf(rohr,Matrix.Translation((0,0,.78))@Matrix.Rotation(math.radians(-34),4,'Y'))
@bau(2,2)
def hosp(T,A):
    apron(2,2);vol(-.05,.1,0,1.5,1.2,.44,'w',.98);rim(-.05,.1,.44,1.46,1.17);teamroof(-.05,.1,.445,.62,.62);box(-.05,.1,.46,.42,.13,.006,'white',0);box(-.05,.1,.46,.13,.42,.0065,'white',0);door(-.35,-.5,.02,.32,.28,'f','white',5);box(-.35,-.6,.31,.5,.22,.03,'b2',.006);win(.3,-.503,.2,.5,.1,'f',6,.7);win(.698,.1,.2,.8,.1,'r',8,.6,3);[ac(.45,.5-.2*i,.44,.13) for i in range(3)];crate(-.75,-.72,.02,.16,.14,.1,'white');crate(-.55,-.76,.02,.16,.14,.1,'canv');ant(.5,.6,.44,.4);tank_(.82,-.6,.02,.09,.24,'white',False)
@bau(2,2)
def mshop(T,A):
    apron(2,2);vol(-.05,.1,0,1.5,1.25,.46,'w',.99);[prof([(-.8,.46),(-.05,.72),(.7,.46),(.7,.5),(-.05,.77),(-.8,.5)],-.55,.76,'rust',.004)];[prof([(-.8,.505),(-.05,.775),(.7,.505),(.7,.52),(-.05,.79),(-.8,.52)],-.5+i*.24,-.47+i*.24,'b2',.002) for i in range(6)];prof([(-.76,.46),(-.05,.71),(.66,.46)],-.5,-.48,mt('w'),0);door(-.05,-.53,.02,.62,.38,'f','b2',7);win(.71,.1,.24,.7,.1,'r',6,.5);cyl(-.05,-.57,.56,.075,.02,'y','gun',10,cx=True);teamroof(.45,.45,.6,.0,.0) if 0 else box(.33,.3,.665,.4,.24,.01,'team',.002,(0,19.5,0));stack(-.72,.6,.0,.07,.95,'w',False);[drum(.6+.08*i,-.75,.02,'rust') for i in range(4)];wheel(-.72,-.72,.09,.06);box(-.5,-.76,.02,.2,.12,.08,'steel',.01)
@bau(2,2)
def oil(T,A):
    apron(2,2);box(-.2,.2,.0,1.1,1.1,.1,'conc2',.012);lattice(-.2,.2,.1,1.5,.62,8,'rust',.3);box(-.2,.2,1.6,.26,.26,.06,'gun',.006);rail([(-.06,.06),(-.06,.34),(-.34,.34),(-.34,.06),(-.06,.06)],1.66);box(-.2,.2,.1,.2,.2,.2,'b2',.01);tube([(-.2,.2,.3),(-.2,.2,1.6)],.016,'steel');box(-.2,.2,.62,.1,.1,.14,'crane',.008);tank_(.62,.5,.02,.24,.36);tank_(.62,-.05,.02,.2,.3,'b2');pipe([(.1,.2,.16),(.4,.2,.16),(.62,.2,.16)],.03);pipe([(.62,.05,.2),(.62,-.5,.2),(.3,-.62,.2)],.026)
    vol(-.1,-.7,0,.6,.32,.26,'w',.96);win(-.18,-.865,.12,.24,.07,'f',3,.6);mandoor(.1,-.865,.02);ac(-.2,-.7,.26,.12);beacon(-.2,.2,1.66,.1);[drum(.5+.08*i,-.76,.02,'rust') for i in range(5)]
# ================================================================ Stellungen 1x1 (drehender Teil liegt in T)
def sock(r=.42,h=.14,bagsq=False):
    apron(1,1,.0)
    if not G():plan([(math.cos(a*math.pi/4+.39)*r*1.08,math.sin(a*math.pi/4+.39)*r*1.08) for a in range(8)],0,h,'Aw',top=.88,mirror=False,bev=.014);[box(math.cos(a*math.pi/4)*r*.955,math.sin(a*math.pi/4)*r*.955,h*.3,.016,.16,h*.45,'team' if a in(6,0) else 'b2',.003,(0,-22,a*45)) for a in range(8)]
    else:plan([(math.cos(a*math.pi/3)*r*1.12,math.sin(a*math.pi/3)*r*1.12) for a in range(6)],0,h,'Gw',top=.82,mirror=False,bev=.012);[horn(math.cos(a*math.pi/3)*r*1.0,math.sin(a*math.pi/3)*r*1.0,.0,h+.2,-math.cos(a*math.pi/3)*.05,-math.sin(a*math.pi/3)*.05,.035) for a in range(6)];[box(math.cos(a)*r*.89,math.sin(a)*r*.89,h*.3,.016,.18,h*.45,'team',.003,(0,-28,math.degrees(a))) for a in(-math.pi/6,-math.pi/2)]
    cyl(0,0,h,r*.68,.03,'z','gun',30)
@bau(1,1)
def mg(T,A):
    g=G();apron(1,1,.0);n=8;r=.44;plan([(math.cos(a*math.pi/4+.39)*r,math.sin(a*math.pi/4+.39)*r) for a in range(8)],0,.17,mt('w'),top=.94,mirror=False,bev=.014);plan([(math.cos(a*math.pi/4+.39)*r*.86,math.sin(a*math.pi/4+.39)*r*.86) for a in range(8)],.17,.235,'dark',mirror=False,bev=0);[box(math.cos(a*math.pi/4+.39)*r*.86,math.sin(a*math.pi/4+.39)*r*.86,.16,.07,.07,.09,mt('w'),.008,(0,0,a*45+22)) for a in range(8)]
    plan([(math.cos(a*math.pi/4+.39)*r*1.06,math.sin(a*math.pi/4+.39)*r*1.06) for a in range(8)],.235,.3,mt('w'),top=.86,mirror=False,bev=.016);plan([(math.cos(a*math.pi/4+.39)*r*.62,math.sin(a*math.pi/4+.39)*r*.62) for a in range(8)],.3,.32,mt('r'),mirror=False,bev=.006);bags(0,0,.5,190,350,2,.9);box(.0,-.28,.302,.3,.07,.012,'team',.003);box(.28,.0,.302,.07,.3,.012,'team',.003);ant(-.2,.2,.31,.35)
    T_(T);cyl(0,0,.32,.1,.03,'z','gun',20);box(-.02,0,.35,.14,.1,.07,'b',.01);both(lambda s:barrel(.03,s*.028,.39,.24,.011,brake=1,sleeve=False));box(.07,0,.35,.02,.2,.12,'b2',.006,(0,-12,0));box(-.03,.075,.35,.08,.04,.05,'canv',.005)
def turm(T,h=.17,w=.24):
    T_(T);cyl(0,0,h,w*1.05,.03,'z','b2',26)
@bau(1,1)
def tur(T,A):
    sock();turm(T);
    if not G():plan([(.23,.1),(.14,.19),(-.18,.2),(-.27,.12)],.2,.36,'b',top=[(.12,.08),(.06,.13),(-.17,.14),(-.23,.09)],bev=.014);both(lambda s:box(-.04,s*.172,.25,.18,.02,.07,'team',.005,(s*-20,0,0)))
    else:plan([(.28,.05),(.08,.2),(-.2,.2),(-.32,.1)],.2,.36,'b',top=[(.1,.04),(.0,.1),(-.18,.12),(-.25,.07)],bev=.01);both(lambda s:prof([(.08,.22),(-.16,.23),(-.32,.32),(-.33,.4),(-.16,.32),(0,.29)],s*.19,s*.212,'team',.004))
    hatch(-.1,.04,.36,.05);peri(.02,-.05,.36);box(-.27,0,.24,.06,.18,.08,'b2',.006);box(.18,0,.24,.1,.12,.09,'b2',.012);barrel(.17,0,.29,.5,.026,brake=2 if G() else 1)
@bau(1,1)
def sam(T,A):
    sock(.4,.12);bags(0,0,.5,195,345,2,.9);turm(T,.15,.2);box(-.02,0,.18,.16,.3,.1,'b',.012);both(lambda s:(prof([(-.1,.2),(.1,.2),(.05,.36),(-.05,.36)],s*.14,s*.165,'team',.005),[barrel(.0,s*(.05+k*.045),.33,.48,.0135,brake=2,sleeve=False,el=38) for k in(0,1)]));box(-.05,0,.28,.18,.24,.1,'b2',.01,(0,-38,0));box(-.14,0,.2,.1,.14,.14,'canv',.012);dish(-.08,.0,.47,.075,20)
@bau(1,1)
def rkt(T,A):
    sock(.42,.14);turm(T);box(0,0,.2,.14,.12,.2,'b2',.012);both(lambda s:(pod(.0,s*.17,.37,3,2,.03,.36,'b','red' if not G() else 'crane',el=14),box(-.02,s*.262,.32,.2,.014,.1,'team',.003,(0,-14,0))));box(-.06,0,.4,.12,.1,.08,'b',.01);dish(-.05,0,.55,.07,25);both(lambda s:smoke(.02,s*.06,.4,s,2))
@bau(1,1)
def plas(T,A):
    sock(.42,.16);g=G();cyl(0,0,.19,.2,.3,'z',mt('w'),24,r2=.14);[xf(lambda:prof([(.16,.1),(.32,.08),(.24,.5),(.13,.84),(.1,.82),(.17,.5)],-.028,.028,'b' if not g else 'gun',.006),Matrix.Rotation(k*math.pi/2+math.pi/4,4,'Z')) for k in range(4)];[cyl(0,0,.46+i*.07,.13-.01*i,.03,'z','steel',24) for i in range(4)];cyl(0,0,.48,.08,.28,'z','cy' if not g else 'hot',20);ball(0,0,.86,.1,'cy' if not g else 'hot',seg=20);tube([(math.cos(a*math.pi/12)*.13,math.sin(a*math.pi/12)*.13,.86) for a in range(24)],.012,'gun',2,True);tube([(math.cos(a*math.pi/12)*.195,math.sin(a*math.pi/12)*.195,.3) for a in range(24)],.016,'team',2,True)
@bau(1,1)
def laser(T,A):
    sock(.4,.16);g=G();vol(0,0,.18,.34,.34,.5,'w',.62);[box(math.cos(a)*.13,math.sin(a)*.13,.3,.012,.09,.24,'team',.003,(0,-7,math.degrees(a))) for a in(0,-math.pi/2)];[pipe([(sx*.22,-.2,.05),(sx*.2,-.18,.35),(sx*.1,-.1,.5)],.018,'rust' if g else 'steel') for sx in(-1,1)]
    T_(T);cyl(0,0,.68,.12,.04,'z','gun',22);both(lambda s:prof([(-.08,.72),(.08,.72),(.05,.92),(-.05,.92)],s*.1,s*.125,'b',.005));xf(lambda:(cyl(-.2,0,0,.075,.3,'x','b',22),cyl(.1,0,0,.09,.05,'x','b2',22),cyl(.15,0,0,.075,.1,'x','gun',22,r2=.09),cyl(.245,0,0,.075,.012,'x','hot',22),[cyl(-.14+i*.07,0,0,.084,.018,'x','gun',22) for i in range(3)],box(-.23,0,-.05,.08,.12,.1,'b2',.01),box(-.05,0,.07,.16,.03,.02,'team',.003)),Matrix.Translation((0,0,.88)))
@bau(1,1)
def gap(T,A):
    sock(.42,.16);vol(0,0,.18,.4,.4,.2,'w',.8);lattice(0,0,.38,.4,.12,4,'steel',.8);T_(T);z=.8;cyl(0,0,z,.05,.06,'z','gun',16)
    for k in range(3):
        a=k*2*math.pi/3;xf(lambda:(box(.13,0,-.02,.02,.2,.26,'b',.006),box(.143,0,0,.006,.18,.22,'cell',0),[box(.147,-.075+j*.03,0,.004,.003,.22,'gun',0) for j in range(6)],[box(.147,0,.0+j*.03,.004,.18,.003,'gun',0) for j in range(1,8)],box(.143,0,.226,.01,.18,.014,'team',0)),Matrix.Translation((0,0,z))@Matrix.Rotation(a,4,'Z'))
    cyl(0,0,z+.24,.14,.014,'z','b2',20);cyl(0,0,z+.25,.02,.1,'z','gun',10)
@bau(1,1)
def flamt(T,A):
    sock(.4,.14);cyl(0,0,.17,.16,.3,'z',mt('w'),22,r2=.13);both(lambda s:(cyl(s*.23,.16,.12,.07,.28,'z','rust',18),ball(s*.23,.16,.4,.07,'rust',(1,1,.6),18,True),cyl(s*.23,.16,.24,.072,.04,'z','team',18),pipe([(s*.23,.16,.44),(s*.1,.08,.44)],.014)))
    T_(T);cyl(0,0,.47,.15,.04,'z','gun',22);plan([(.14,.08),(.08,.13),(-.13,.13),(-.17,.08)],.51,.63,'b',top=.85,bev=.012);box(-.02,0,.63,.1,.12,.01,'team',.003);both(lambda s:(cyl(.1,s*.045,.57,.022,.26,'x','gun',14),cyl(.34,s*.045,.57,.03,.06,'x','rust',14,r2=.036),cyl(.4,s*.045,.57,.024,.006,'x','hot',12)));box(.36,0,.525,.03,.03,.02,'hot',0)
@bau(1,1)
def mort(T,A):
    apron(1,1,.0);g=G();plan([(math.cos(a*math.pi/4+.39)*.48,math.sin(a*math.pi/4+.39)*.48) for a in range(8)],0,.03,'conc2',mirror=False);bags(0,0,.42,-60,240,4,1.05);box(-.28,.1,.03,.12,.16,.1,'canv',.008);[cyl(.27,.14+i*.05,.03,.016,.1,'z','steel',10,r2=.008) for i in range(3)];box(.0,-.435,.05,.2,.02,.06,'team',.004);box(.435,.0,.06,.02,.2,.06,'team',.004)
    T_(T);cyl(0,0,.03,.2,.03,'z','gun',26);box(-.1,0,.05,.16,.18,.06,'b2',.01);barrel(-.1,0,.1,.44,.042,brake=0,sleeve=False,el=58);both(lambda s:tube([(.14,s*.12,.06),(.05,s*.03,.36)],.014,'steel'));both(lambda s:prof([(-.16,.06),(.02,.06),(-.04,.2),(-.14,.2)],s*.075,s*.095,'b',.005));box(-.08,.1,.2,.06,.01,.05,'team',.002)
@bau(1,1)
def how(T,A):
    sock(.43,.1);bags(0,0,.5,195,345,2,.9);turm(T,.13,.24);both(lambda s:(prof([(-.02,.18),(-.38,.13),(-.4,.17),(-.02,.24)],s*.06,s*.1,'b2',.006),prof([(-.1,.18),(.1,.18),(.05,.36),(-.06,.36)],s*.075,s*.1,'b',.006)));prof([(.1,.2),(.13,.2),(.09,.46),(.06,.46)],-.2,-.05,'b',.004);prof([(.1,.2),(.13,.2),(.09,.46),(.06,.46)],.05,.2,'b',.004);both(lambda s:box(.107,s*.125,.3,.012,.09,.07,'team',.002,(0,-9,0)));barrel(-.12,0,.31,.76,.028,brake=2,el=24)
@bau(1,1)
def gat(T,A):
    sock(.42,.14);turm(T);plan([(.14,.1),(.08,.16),(-.16,.16),(-.2,.1)],.2,.36,'b',top=.86,bev=.012);box(-.02,0,.36,.12,.14,.012,'team',.003)
    def gu(s):
        y=s*.23;box(-.02,y,.24,.22,.09,.13,'b2',.01);box(-.02,y+s*.05,.27,.14,.012,.07,'team',.003);cyl(.08,y,.31,.045,.05,'x','gun',18);[cyl(.1,y+math.cos(a*math.pi/3)*.026,.31+math.sin(a*math.pi/3)*.026,.0085,.34,'x','gun',8) for a in range(6)];[cyl(q,y,.31,.04,.014,'x','steel',18) for q in(.22,.36,.42)]
    both(gu);dish(-.12,0,.45,.08,25);cyl(-.12,0,.36,.02,.08,'z','gun',10)

@bau(1,1)
def lfence(T,A):
    g=G();apron(1,1,-.12);vol(0,0,0,.34,.34,.1,'conc2',.9)
    if not g:vol(0,0,.1,.2,.2,.5,'w',.72);[box(sx*.09,sy*.09,.1,.05,.05,.5,'gun',.004,(0,0,45)) for sx in(-1,1) for sy in(-1,1)];vol(0,0,.6,.2,.2,.05,'r',.8)
    else:vol(0,0,.1,.22,.22,.42,'w',.6);[horn(sx*.12,sy*.12,.06,.62,-sx*.05,-sy*.05,.03) for sx in(-1,1) for sy in(-1,1)]
    for z in(.2,.34,.48):[box(dx*.082,dy*.082,z-.015,.03+.012*abs(dy),.03+.012*abs(dx),.03,'hot',.003) for dx,dy in((1,0),(-1,0),(0,1),(0,-1))]
    box(0,-.115,.12,.1,.02,.05,'team',.003);box(.115,0,.12,.02,.1,.05,'team',.003);beacon(0,0,.65,.02,'red')
@bau(2,2)
def rig(T,A):
    """Bohrinsel: Stahlplattform auf vier Beinen, Bohrturm, Tank und Abfackelrohr"""
    g=G()
    for x in(-.66,.66):
        for y in(-.66,.66):cyl(x,y,-.25,.1,.68,'z','rust',20);cyl(x,y,-.02,.125,.06,'z','gun',20);[cyl(x,y,.12+i*.1,.108,.015,'z','b2',20) for i in range(3)]
    for a,b in(((-.66,-.66),(.66,-.66)),((.66,-.66),(.66,.66)),((-.66,-.66),(-.66,.66)),((-.66,.66),(.66,.66))):tube([(*a,.06),(*b,.38)],.022,'steel');tube([(*a,.38),(*b,.06)],.022,'steel')
    box(0,0,.42,1.72,1.72,.09,mt('w'),.014);box(0,0,.505,1.64,1.64,.008,'dark',0);[box(0,-.75+i*.15,.512,1.6,.012,.004,'b2',0) for i in range(11)];both(lambda s:(box(0,s*.866,.435,1.6,.01,.05,'haz',0),box(s*.866,0,.435,.01,1.6,.05,'haz',0)))
    rail([(-.83,-.83),(.83,-.83),(.83,.83),(-.83,.83),(-.83,-.83)],.51);lattice(.12,.12,.51,1.35,.5,8,'rust' if g else 'crane',.3);box(.12,.12,1.86,.22,.22,.06,'gun',.006);tube([(.12,.12,.5),(.12,.12,1.86)],.018,'steel');box(.12,.12,1.0,.1,.1,.12,'team',.006);beacon(.12,.12,1.92,.1)
    vol(-.42,.42,.51,.62,.6,.34,'w',.97);rim(-.42,.42,.85,.58,.56);teamroof(-.42,.42,.855,.3,.3);win(-.42,.112,.68,.44,.08,'f',5,.7);win(-.105,.42,.68,.4,.08,'r',4,.6);ac(-.6,.6,.86,.1)
    tank_(-.5,-.42,.51,.2,.34);tank_(-.05,-.56,.51,.14,.24,'b2');pipe([(-.5,-.42,.58),(-.05,-.42,.58),(.12,.0,.58)],.028);crate(.62,.55,.51,.2,.16,.12,'b2');[drum(.5+.09*i,.3,.51,'rust') for i in range(3)]
    tube([(.6,-.5,.55),(1.12,-1.02,1.02)],.026,'rust');tube([(.75,-.5,.55),(1.0,-.9,.9)],.012,'steel');ball(1.13,-1.03,1.05,.05,'hot',seg=12)
