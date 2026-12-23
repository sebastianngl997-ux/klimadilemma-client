# Stahlmauer, Sandsäcke, Tore als Baukasten. Jede Nachbarschaft (Bits N=1 S=2 O=4 W=8, Spielrichtungen) ist ein eigenes Teil;
# an jeder Feldgrenze sitzt dieselbe Rippe, die BEIDE Nachbarteile zeigen - dadurch gibt es keine Fugen.
#   blender -b -P mauer.py -- <ausgabe> <q|f> wall_f0 wall_f1 sand gate_f0 gatev_f0 gate2_f0 gate2v_f0 ...
import sys,os,math,json,random,bpy
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import kit,render,bau
from kit import *
from bau import horn,beacon,G,win,mandoor,ladder
from render import scene,shoot,shadow,under,show
from rbau import crop,clean
from PIL import Image
PX=128;WH=.4
DEF.update({'Sw':dict(seam=0,col=(.33,.345,.345),rough=.42,metal=.55,wear=.6,edge=(.62,.62,.6),var=.1,dust=.35,run=.5,chip=(.16,.07,.03),oil=.3),
 'Sr':dict(col=(.15,.16,.165),rough=.45,metal=.5,wear=.6,edge=(.5,.5,.48),var=.12,dust=.4,oil=.3),
 'Sp':dict(col=(.27,.285,.285),rough=.4,metal=.55,wear=.75,edge=(.66,.66,.64),var=.16,dust=.4,run=.6,chip=(.17,.07,.03),oil=.4)})
def W_():return 'Sw' if not G() else 'Gw'
def R_():return 'Sr' if not G() else 'Gr'
D4=((0,1),(0,-1),(1,0),(-1,0))      # N S O W in Blender-Koordinaten (y gespiegelt)
def vol(*a,**k):a=list(a);a[6:7]=[{'w':W_(),'r':R_()}.get(a[6],a[6])] if len(a)>6 else [];return bau.vol(*a,**k)
def rot(dx,dy):return Matrix.Rotation(math.atan2(dy,dx),4,'Z')
def rib(x):
    """Rippe auf der Feldgrenze: von beiden Nachbarn gleich gezeichnet"""
    if not G():prof2([(-.15,0),(-.15,.05),(-.105,WH+.02),(.105,WH+.02),(.15,.05),(.15,0)],x-.035,x+.035,'Sr');box(x,0,WH+.02,.05,.13,.02,'gun',.004);both(lambda s:box(x,s*.128,.17,.03,.012,.1,'team',.002,(s*7,0,0)))
    else:prof2([(-.155,0),(-.15,.08),(-.09,WH+.02),(.09,WH+.02),(.15,.08),(.155,0)],x-.035,x+.035,'Gr');horn(x,0,WH,.2,0,0,.035);both(lambda s:box(x,s*.125,.17,.03,.012,.1,'team',.002,(s*9,0,0)))
def prof2(P,x0,x1,m):   # Querschnitt (y,z) entlang x
    n=len(P);return mesh([(x0,y,z) for y,z in P]+[(x1,y,z) for y,z in P],[tuple(range(n))[::-1],tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],m,.006)
def arm(a,b,dmg=0):
    """Wandstück entlang +x von a bis b"""
    w=W_();r=R_();h=WH-(.0 if not dmg else .0)
    prof2([(-.13,0),(-.13,.04),(-.085,h),(.085,h),(.13,.04),(.13,0)],a,b,w);prof2([(-.155,0),(-.15,.06),(-.12,.075),(.12,.075),(.15,.06),(.155,0)],a,b,'conc2');box((a+b)/2,0,h,b-a,.12,.018,r,.004)
    n=max(1,round((b-a)/.21))
    for i in range(n):
        x=a+(b-a)*(i+.5)/n;q=(b-a)/n-.03
        for s in(-1,1):
            if dmg and (i+s)%2:box(x,s*.108,.13,q,.012,.2,'dark',.003,(s*7.5,0,0));continue
            box(x,s*.112,.115,q,.016,.235,'Sp' if not G() else 'b2',.005,(s*7.5,0,0));[box(x+dx*(q/2-.018),s*(.126-.02*(dz>.2)),.0+dz,.01,.012,.01,'steel',0) for dx in(-1,1) for dz in(.15,.31)]
def post(big=False,dmg=0):
    """Eckpfeiler / Kopfstück"""
    w=.36
    vol(0,0,0,w+.05,w+.05,.09,'conc2',.93);vol(0,0,.08,w,w,WH-.03,'w',.8);vol(0,0,WH+.05,w*.9,w*.9,.045,'r',.88);[box(sx*w*.44,sy*w*.44,.08,.05,.05,WH-.02,'gun',.006,(0,0,45)) for sx in(-1,1) for sy in(-1,1)]
    for dx,dy in D4:box(dx*.158,dy*.158,.19,.012 if dx else .13,.012 if dy else .13,.09,'team',.003,(dy*6.5,-dx*6.5,0))
    if G():[horn(sx*.11,sy*.11,WH+.05,.17,-sx*.03,-sy*.03,.028) for sx in(-1,1) for sy in(-1,1)]
    else:box(0,0,WH+.095,.12,.12,.02,'gun',.004);box(0,0,WH+.115,.06,.06,.018,'amb',.004)
def wall(mask,row):
    d=[k for k in range(4) if mask>>k&1];dmg=row==1
    straight=mask in(3,12)
    for k in d:xf(lambda:(arm(0 if straight else .15,.5,dmg),rib(.5)),rot(*D4[k]))
    if row==2:   # Turmsockel für Waffen
        vol(0,0,0,.92,.92,.1,'conc2',.95);vol(0,0,.09,.86,.86,WH-.05,'w',.86);vol(0,0,WH+.03,.8,.8,.05,'r',.95);cyl(0,0,WH+.08,.3,.012,'z','gun',30)
        for dx,dy in D4:
            xf(lambda:(box(.398,0,.17,.014,.3,.13,'team',.004,(0,-7.5,0)),[box(.405,s*.25,.12,.02,.12,.24,'Sp' if not G() else 'b2',.005,(0,-7.5,0)) for s in(-1,1)]),rot(dx,dy))
        [box(sx*.335,sy*.335,.3,.07,.07,WH-.17,R_(),.01,(0,0,45)) for sx in(-1,1) for sy in(-1,1)]
        if G():[horn(sx*.38,sy*.38,WH+.05,.22,-sx*.03,-sy*.03,.04) for sx in(-1,1) for sy in(-1,1)]
    elif straight:
        rr=rot(*D4[d[0]]);xf(lambda:(prof2([(-.14,0),(-.14,.05),(-.095,WH+.012),(.095,WH+.012),(.14,.05),(.14,0)],-.018,.018,R_())),rr)
    else:post(dmg=dmg)
    if dmg:
        rn=random.Random(mask);
        for i in range(9):a=rn.random()*6.28;r=.2+rn.random()*.22;box(math.cos(a)*r,math.sin(a)*r,.0,.03+rn.random()*.05,.03+rn.random()*.03,.02+rn.random()*.02,rn.choice(('conc2','b2','rust')),.004,(rn.random()*30,0,rn.random()*360))
        [ball(rn.uniform(-.12,.12),rn.uniform(-.12,.12),WH-.02+(.06 if not straight else .02),.05,'dark',(1,1,.35),10) for _ in range(3)]
def bag(x,y,z,rz,sd):
    rn=random.Random(sd);o=ball(0,0,0,.078,'sand',(1,.56,.42),12);o.data.transform(Matrix.Translation((x,y,z+.03))@Matrix.Rotation(rz+rn.uniform(-.09,.09),4,'Z')@Matrix.Rotation(rn.uniform(-.07,.07),4,'X'))
    t=cyl(0,0,0,.012,.02,'x','canv',8);t.data.transform(Matrix.Translation((x+math.cos(rz)*.078,y+math.sin(rz)*.078,z+.03))@Matrix.Rotation(rz,4,'Z'))
def sandrow(a,b,k,dmg=0):
    """Säcke entlang Richtung k; Lage nur vom Rasterplatz abhängig -> Nachbarfelder zeigen am Rand dieselben Säcke"""
    ax=k>=2;sg=1 if k in(0,2) else -1
    for lay,(ys,off) in enumerate((((-.075,.0,.075),0),((-.045,.045),.0625),((0,),0))):
        if dmg and lay==2:continue
        for yi,yo in enumerate(ys):
            for i in range(-5,6):
                p=i*.125+off
                if p<a-.001 or p>b+.03:continue
                q=round((sg*p)%1*16);sd=q*31+lay*7+yi*3+(1000 if ax else 0)
                if dmg and lay==1 and q%5==0:continue
                x,y=(sg*p,yo) if ax else(yo,sg*p);bag(x,y,lay*.058,0 if ax else math.pi/2,sd)
def sand(mask,row):
    d=[k for k in range(4) if mask>>k&1]
    if row<2:
        for k in d:sandrow(0,.5,k,row)
        if mask not in(3,12):
            for lay,(r,n) in enumerate(((.13,6),(.09,4),(0,1))):
                for i in range(n):a=i*2*math.pi/n+lay*.5;bag(math.cos(a)*r,math.sin(a)*r,lay*.058+.002,a+math.pi/2,i+lay*9)
        return
    n=17
    for lay in range(4):   # Ring um die Stellung, geteilt in hintere und vordere Hälfte
        r=.45-.012*lay
        for i in range(n):
            a=(i+.5*(lay%2))*2*math.pi/n+.05;x,y=math.cos(a)*r,math.sin(a)*r;front=(x-y)>-.02
            if front==(row==3):bag(x,y,lay*.056,a+math.pi/2,i*5+lay)
    if row==2:
        for k in d:
            if D4[k] in((0,1),(-1,0)):sandrow(.47,.5,k)
    else:
        for k in d:
            if D4[k] in((0,-1),(1,0)):sandrow(.47,.5,k)
def gate(n,vert,q,front):
    """Tor über n Felder: Endpfeiler übernehmen das Mauerprofil, das Blatt versinkt im Boden (q=0 zu, 1 offen)"""
    L=n/2;big=n>3;pw=.42 if not big else .62;H=.66 if not big else .8;M=Matrix.Rotation(math.pi/2 if vert else 0,4,'Z')
    # hinten: im Bild oben. waagerecht: -x ist hinten; senkrecht (+y ist hinten) -> nach Drehung liegt +x bei +y
    def pylon(s):
        c=s*(L-.12-pw/2);rib(s*L)
        xf(lambda:arm(0,.16),Matrix.Translation((s*(L-.16),0,0)) if s>0 else Matrix.Translation((s*L,0,0)))
        vol(c,0,0,pw+.08,.56,.1,'conc2',.95);vol(c,0,.09,pw,.48,H-.09,'w',.86);vol(c,0,H,pw*.92,.44,.05,'r',.92);box(c-s*pw*.46,0,.1,.05,.16,H-.12,'gun',.006);both(lambda t:(box(c,t*.226,.22,pw*.6,.012,.16,'team',.003,(t*2.5,0,0)),box(c-s*pw*.3,t*.243,.1,.07,.012,.12,'haz',.002)))
        if G():[horn(c+a*pw*.4,b*.19,H,.26,-a*.04,-b*.04,.04) for a in(-1,1) for b in(-1,1)]
        else:box(c,0,H+.05,pw*.4,.2,.05,'b2',.006)
        box(c-s*pw*.25,0,H+.05,.05,.05,.04,'gun',.004);box(c-s*pw*.25,0,H+.09,.04,.04,.03,'red' if q<.5 else 'cy',.008)
        if big:both(lambda t:tube([(c,t*.2,H),(c,t*.12,1.28)],.03,'crane' if not G() else 'rust'))
    def leaf():
        W=2*(L-.12-pw);z=-q*(WH+.06);h=WH+.02;box(0,0,z,W,.1,h,'b2',.008);m=6 if not big else 10
        for i in range(m):
            x=-W/2+W*(i+.5)/m;q_=W/m-.03
            for s in(-1,1):box(x,s*.056,z+.05,q_,.022,h-.15,'Sp' if not G() else 'Gr',.006);box(x,s*.06,z+h-.085,q_,.018,.05,'haz' if i in(m//2-1,m//2) else 'gun',.002)
        box(0,0,z+h,W,.07,.02,'gun',.004);both(lambda s:box(0,s*.069,z+.15,W*.16,.008,.12,'team',.002))
    def f():
        bk=1 if vert else -1
        if not front:
            box(0,0,0,2*L-.5,.4,.012,'conc2',.003);both(lambda s:box(0,s*.075,.0125,2*(L-.12-pw),.03,.003,'gun',0));both(lambda s:box(0,s*.165,.0125,2*(L-.12-pw),.045,.0015,'haz',0));pylon(bk);leaf()
        else:
            pylon(-bk)
            if big:   # Portalträger
                m='crane' if not G() else 'rust';X=L-.12-pw/2;[tube([(-X,t*.12,z),(X,t*.12,z)],.02,m) for t in(-1,1) for z in(1.28,1.4)];[tube([(-X+i*.2,t*.12,1.28),(-X+.1+i*.2,t*.12,1.4),(-X+.2+i*.2,t*.12,1.28)],.008,m,1) for i in range(int(2*X/.2)) for t in(-1,1)];box(0,0,1.18,.7,.05,.1,'gun',.006);both(lambda t:box(0,t*.03,1.195,.62,.01,.07,'team',.002));[box(x,0,1.24,.05,.05,.03,'lit',.004) for x in(-.8,.8)]
    xf(f,M)
def sheet(out,key,ims,cols,ax,ay,extra={}):
    bb=crop(ims);bb=(max(0,bb[0]-1),max(0,bb[1]-1),bb[2]+1,bb[3]+1);fw,fh=bb[2]-bb[0],bb[3]-bb[1];rows=(len(ims)+cols-1)//cols;sh=Image.new('RGBA',(fw*cols,fh*rows))
    for i,im in enumerate(ims):sh.paste(im.crop(bb),((i%cols)*fw,(i//cols)*fh))
    sh.save(os.path.join(out,key+'.webp'),quality=90,alpha_quality=94,method=6);return {key:dict(w=fw*cols,h=fh,na=rows,n=cols,fw=fw,ax=round(ax-bb[0],1),ay=round(ay-bb[1],1),px=PX,g=2,**extra)}
if __name__=='__main__':
    a=sys.argv[sys.argv.index('--')+1:];out,md,names=a[0],a[1],a[2:];os.makedirs(out,exist_ok=True)
    for name in names:
        t,_,f=name.partition('_f');kit.style('G' if f=='1' else 'A');gt=t.startswith('gate');n=5 if '2' in t else 3;SZ=230 if not gt else int(n*.7071*PX*1.0+260);SZ+=SZ%2;ax,ay=SZ/2,SZ/2+.12*SZ;tmp=os.path.join(out,'_w%s.png'%name);ims=[]
        rows={'wall':3,'sand':4}.get(t,2);jobs=[(m,r) for r in range(rows) for m in range(16)] if not gt else [(k,0) for k in range(8)]+[(0,1),(7,1)]
        if md=='q':jobs=[(m,r) for r in range(rows) for m in(12,3,5,15)] if not gt else [(0,0),(3,0),(7,0),(0,1)]
        for m,r in jobs:
            sc,g=scene(PX,SZ,SZ,16 if md=='q' else 48);g.hide_render=False;L=kit.group([])
            if gt:gate(n,t.endswith('v'),m/7,r==1)
            else:(wall if t=='wall' else sand)(m,r)
            L=kit.fuse(L);piv=bpy.data.objects.new('p',None);sc.collection.objects.link(piv)
            for o in L:o.parent=piv
            bpy.context.view_layer.update();g.visible_camera=True;g.is_holdout=True;im=shoot(sc,tmp)
            if gt:g.visible_camera=False;im=under(shadow(sc,g,[o for o in L],piv,tmp,PX),im)
            ims.append(clean(im))
        if md=='q':
            W=Image.new('RGBA',(SZ*4,SZ*(len(ims)//4)),(116,120,92,255));[W.alpha_composite(im,((i%4)*SZ,(i//4)*SZ)) for i,im in enumerate(ims)];W.convert('RGB').save(os.path.join(out,'w_%s.png'%name))
        else:
            M=sheet(out,'iso_'+name,ims[:8] if gt else ims,8 if gt else 16,ax,ay)
            if gt:M.update(sheet(out,'iso_'+name+'_v',ims[8:],2,ax,ay))
            json.dump(M,open(os.path.join(out,'w_'+name+'.meta.json'),'w'))
        os.remove(tmp);print('OK',name,flush=True)
