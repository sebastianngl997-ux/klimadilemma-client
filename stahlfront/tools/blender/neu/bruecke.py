# Brücke (2 Felder breit, erhöht, damit Schiffe darunter durchfahren): zwei Richtungen, feldweise zusammensetzbar
#   python bruecke.py -- <ausgabe> [Feldzahl]
import sys,os,math,json
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import bpy,kit,render
from kit import *
from PIL import Image
out=sys.argv[sys.argv.index('--')+1];N=int((sys.argv+['x'])[sys.argv.index('--')+2]) if len(sys.argv)>sys.argv.index('--')+2 else 14;PX=128;H=.5
def hz(x):   # Fahrbahnhöhe: Rampe vom Ufer (-.4) bis zum Ende des ersten Feldes, gespiegelt am anderen Ufer
    s=min(x,N-x);t=max(0,min(1,(s+.4)/1.5));return H*t*t*(3-2*t)
def streifen(y0,y1,z0,z1,m,bev=.01,a=-.4,b=None,st=.1):
    """Band entlang der Brücke, folgt der Fahrbahnhöhe; z relativ zur Fahrbahn"""
    b=N+.4 if b is None else b;X=[a+(b-a)*i/round((b-a)/st) for i in range(round((b-a)/st)+1)];v=[];f=[]
    for x in X:h=hz(x);v+=[(x,y0,h+z0),(x,y1,h+z0),(x,y1,h+z1),(x,y0,h+z1)]
    for i in range(len(X)-1):
        p=i*4;q=p+4
        for j in range(4):k=(j+1)%4;f.append((p+j,q+j,q+k,p+k))
    f+=[(3,2,1,0),tuple(len(v)-4+i for i in range(4))];return mesh(v,f,m,bev)
def deck():
    kit.MATS['bdeck']=kit.paint('bdeck',(.115,.113,.108),rough=.92,wear=.15,edge=(.3,.3,.29),dust=.35,var=.12,grime=.6)
    kit.MATS['trag']=kit.paint('trag',(.14,.155,.15),rough=.6,metal=.3,wear=.5,edge=(.34,.33,.3),dust=.3,run=.7,chip=(.2,.08,.03))
    streifen(-.86,.86,-.07,0,'bdeck',0)
    for s in(-1,1):
        streifen(min(s*.86,s*.98),max(s*.86,s*.98),-.09,.045,'conc',.012)      # Gehwegkappe
        streifen(min(s*.93,s*.955),max(s*.93,s*.955),-.24,-.09,'trag',.004,.0,N);streifen(min(s*.9,s*.985),max(s*.9,s*.985),-.255,-.235,'trag',.004,.0,N)
        for z in(.10,.155,.21):streifen(s*.92-.009,s*.92+.009,z-.008,z+.008,'steel',0)
        for i in range(N*4+1):
            x=i/4;box(x,s*.92,hz(x)+.03,.022,.022,.185,'steel',.003)
            box(x,s*.945,hz(x)-.235,.02,.05,.145,'trag',.003)
        for i in range(N):
            if i%2==0:x=i+.5;box(x,s*.92,hz(x)+.21,.05,.05,.05,'conc',.01);ball(x,s*.92,hz(x)+.285,.024,'lit',seg=8)
    for i in range(N+1):   # Dehnfugen je Feld: hier darf das Bild geteilt werden
        x=i;box(x,0,hz(x)-.002,.03,1.72,.006,'steel',0)
    for i in range(N*2):
        x=i/2+.25;h=(hz(x+.12)-hz(x-.12))/.24
        box(x,0,hz(x)+.001,.24,.035,.003,'white',0,rot=(0,-math.degrees(math.atan(h)),0))
    for s in(-1,1):
        for q in(-.3,N+.3):box(q,s*.95,-.05,.34,.16,.34,'conc',.02);box(q,s*.95,.29,.1,.17,.03,'haz',.004)
def pfeiler():
    box(0,0,-.35,.2,1.5,.62,'conc2',.03);box(0,0,.2,.28,1.78,.09,'conc',.02)
    for s in(-1,1):cyl(0,s*.75,-.35,.1,.62,'z','conc2',18)
def bild(fn,name,W,Hh,mitte):
    M={}
    for d in(0,1):
        sc,g=render.scene(PX,W,Hh,24);kit.style('N');H_=kit.group([]);fn();L=kit.fuse(H_);p=bpy.data.objects.new('p',None);sc.collection.objects.link(p)
        for o in L:o.parent=p;o.location.x-=mitte
        g.hide_render=True;p.rotation_euler.z=-d*math.pi/2;im=render.shoot(sc,os.path.join(out,'_b.png'));r,gg,b,al=im.split();im.putalpha(al.point(lambda v:0 if v<10 else v));bb=im.getbbox();bb=(max(0,bb[0]-1),max(0,bb[1]-1),bb[2]+1,bb[3]+1);im=im.crop(bb);k='iso_%s_%s'%(name,'xy'[d]);im.save(os.path.join(out,k+'.webp'),quality=90,alpha_quality=95,method=6)
        M[k]=dict(w=im.width,h=im.height,ax=round(W/2-bb[0],1),ay=round(Hh/2+.12*W-bb[1],1),px=PX,**({'nt':N} if name=='bruecke' else {}));print(k,M[k],flush=True)
    json.dump(M,open(os.path.join(out,name+'.meta.json'),'w'))
os.makedirs(out,exist_ok=True);w=int((N+3)*.7072*PX)//4*4;bild(deck,'bruecke',w,w,N/2);bild(pfeiler,'pfeiler',400,400,0);os.remove(os.path.join(out,'_b.png'))
