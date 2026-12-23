# Entfaltung: aus dem Baufahrzeug wird die Basis (16 Bilder). blender -b -P entfalt.py -- <ausgabe> <q|f> 0|1
import sys,os,math,json,bpy
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import kit,bau,units
from kit import *
from bau import ease,TAG
from render import scene,shoot,shadow,under,show
from rbau import clean,crop
from PIL import Image
a=sys.argv[sys.argv.index('--')+1:];out,md,f=a[:3];N=16;px=128;SZ=964;kit.style('G' if f=='1' else 'A');name='hq_f'+f;tmp=os.path.join(out,'_u%s.png'%f)
sc,g=scene(px,SZ,SZ,16 if md=='q' else 32);H=kit.group([]);T=[];bau.hq(T,[]);marks=TAG+[(len(H),None)];G_={}
for (i,t),(j,_) in zip(marks,marks[1:]):G_.setdefault(t,[]).extend(H[i:j])
G_={t:kit.fuse(L) for t,L in G_.items()};G_['boom']=kit.fuse(T);M0=kit.group([]);Tm=[];Bm=[];r=units.V['mcv'](Tm,Bm) or {};ms=r.get('s',1)*float(os.environ.get('MS','1.36'));G_['mcv']=kit.fuse(M0+Tm+Bm)
P={}
for t,L in G_.items():
    P[t]=bpy.data.objects.new(t,None);sc.collection.objects.link(P[t])
    for o in L:o.parent=P[t]
# vier Seitenteile klappen aus dem Fahrzeug und werden zur Bodenplatte
LF=[]
for k in range(4):
    L=kit.group([]);w=1.15 if k%2==0 else 1.0;box(.42,0,0,.84,w,.05,kit.STYLE+'r',.01);box(.42,0,.05,.7,w*.8,.02,'b2',.006);[box(.2+i*.2,0,.07,.04,w*.7,.015,'gun',.003) for i in range(4)];box(.8,0,.05,.05,w*.9,.03,'haz',.003);L=kit.fuse(L);h=bpy.data.objects.new('h',None);sc.collection.objects.link(h);LF.append(h)
    for o in L:o.parent=h
    G_['l%d'%k]=L
root=bpy.data.objects.new('r',None);sc.collection.objects.link(root)
for p in list(P.values())+LF:p.parent=root
from mathutils import Matrix,Vector
BA=-1.36*math.pi;BP=Vector((1.1,.95,0))
cx,cy=(-.25,.3) if f=='0' else (-.1,.15)
def pose(q):
    e=lambda a,b:ease(q,a,b);vis=lambda t,on:[show(L,on,on) for L in(G_[t],)]
    s=e(.0,.35);P['ap'].scale=(max(.01,s),max(.01,s),1);vis('ap',s>.02)
    d=e(.36,.6);P['mcv'].location=(cx*e(0,.3),cy*e(0,.3),-.95*d);P['mcv'].scale=(ms,)*3;vis('mcv',d<1)
    o=e(.05,.38)
    for k,h in enumerate(LF):
        a=k*math.pi/2;r_=.36 if k%2==0 else .2;h.location=(cx*e(0,.3)+math.cos(a)*r_,cy*e(0,.3)+math.sin(a)*r_,.1*(1-o)+.02);h.rotation_euler=(0,-math.radians(100*(1-o)),a);vis('l%d'%k,q>.02 and q<.8)
    b=e(.4,.55);P['base'].location=(0,0,-.16*(1-b));vis('base',b>0)
    t1=e(.42,.68);z1=-.68*(1-t1);P['t1'].location=(0,0,z1);vis('t1',t1>0)
    t2=e(.58,.8);z2=z1-.46*(1-t2);P['t2'].location=(0,0,z2);vis('t2',t1>0)
    t3=e(.72,.93);P['t3'].location=(0,0,z2-.75*(1-t3));vis('t3',t2>0)
    if 'kr' in P:c=e(.5,.86);P['kr'].location=(0,0,-1.25*(1-c));vis('kr',c>0);P['boom'].rotation_euler.z=BA;P['boom'].location=BP-Matrix.Rotation(BA,3,'Z')@BP+Vector((0,0,-1.25*(1-c)));vis('boom',c>0)
    c=e(.8,.98);P['pr'].scale=(1,1,max(.01,c));vis('pr',c>0)
g.visible_camera=True;g.is_holdout=True;fr=[];rng=range(N) if md!='q' else (0,2,4,6,7,9,11,15)
for k in rng:
    pose(k/(N-1));bpy.context.view_layer.update();im=shoot(sc,tmp);g.visible_camera=False
    L=[o for t,q in G_.items() for o in q if not o.hide_render and t!='ap'];im=clean(under(shadow(sc,g,L,root,tmp,px),im));g.visible_camera=True
    # unterirdische Teile werfen keinen Schatten nach vorn: Maske genügt, da Schatten unter dem Modell liegt
    fr.append(im);print('b',k,flush=True)
bb=crop(fr);fw,fh=bb[2]-bb[0],bb[3]-bb[1];c=4;sh=Image.new('RGBA',(fw*c,fh*((len(fr)+3)//4)),(0,0,0,0) if md!='q' else (116,120,92,255))
for i,im in enumerate(fr):q=im.crop(bb);(sh.paste(q,((i%c)*fw,(i//c)*fh)) if md!='q' else sh.alpha_composite(q,((i%c)*fw,(i//c)*fh)))
if md=='q':sh.convert('RGB').resize((sh.width//2,sh.height//2)).save(os.path.join(out,'u_%s.png'%name))
else:
    sh.save(os.path.join(out,'iso_%s_u.webp'%name),quality=86,alpha_quality=90,method=6);ax,ay=SZ/2,SZ/2+.12*SZ
    json.dump({'iso_%s_u'%name:dict(w=fw*c,h=fh,na=(len(fr)+3)//4,n=c,fw=fw,nf=N,ax=round(ax-bb[0],1),ay=round(ay-bb[1],1),px=px,g=2)},open(os.path.join(out,'u_'+name+'.meta.json'),'w'))
os.remove(tmp);print('OK',flush=True)
