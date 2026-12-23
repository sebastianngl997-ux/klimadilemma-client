# Gebäude rendern: blender -b -P rbau.py -- <ausgabe> <q|f> <name_f0|name_f1> ...   q = Vorschau, f = Spielblätter (Körper + 32 Richtungen drehender Teil)
import sys,os,math,json,bpy
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import kit,render,bau
from render import scene,shoot,shadow,under,show
from PIL import Image
PX=128
def build(name,bare=False):
    t,_,f=name.partition('_f');kit.style('G' if f=='1' else 'A');bau.BARE[0]=bare;H=kit.group([]);T=[];A=[];r=bau.V[t](T,A) or {};bau.BARE[0]=False;S=[]
    for n,fn in A[:1]:
        for k in range(n):L=kit.group([]);fn(k);S.append(kit.fuse(L))
    ap=[o for o in H if o.data.materials[0].name.startswith('apr')];H=kit.fuse([o for o in H if o not in ap]);ap=kit.fuse(ap);[setattr(o,'name','apron') for o in ap]   # die Bodenplatte wirft keinen Schatten
    return t,H+ap,kit.fuse(T),r,S
def crop(ims):
    bb=None
    for im in ims:
        b=im.split()[3].getbbox()
        if b:bb=b if not bb else(min(bb[0],b[0]),min(bb[1],b[1]),max(bb[2],b[2]),max(bb[3],b[3]))
    return bb
def sheet(out,key,ims,cols,ax,ay):
    bb=crop(ims);bb=(max(0,bb[0]-1),max(0,bb[1]-1),bb[2]+1,bb[3]+1);fw,fh=bb[2]-bb[0],bb[3]-bb[1];rows=(len(ims)+cols-1)//cols;sh=Image.new('RGBA',(fw*cols,fh*rows))
    for i,im in enumerate(ims):sh.paste(im.crop(bb),((i%cols)*fw,(i//cols)*fh))
    sh.save(os.path.join(out,key+'.webp'),quality=89,alpha_quality=92,method=6);return {key:dict(w=fw*cols,h=fh,na=rows,n=cols,fw=fw,ax=round(ax-bb[0],1),ay=round(ay-bb[1],1),px=PX,g=2)}
import numpy as np
def farbe(im,sat=1.12,k=.5,warm=(1.02,1.0,.965)):
    """Bildentwicklung: kräftigere Farben, mehr Tiefe (nur Bildpunkte des Gebäudes)"""
    a=np.asarray(im).astype(np.float32);c=a[...,:3]/255;l=c@np.array([.3,.59,.11],np.float32);l=l[...,None];blau=(c[...,2:3]>c[...,0:1]*1.3);c=l+(c-l)*sat;c=np.where(blau,c,c*np.array(warm,np.float32));c=c.clip(0,1);s=c*c*(3-2*c);c=c+(s-c)*k;c=c*1.06
    a[...,:3]=(c*255).clip(0,255);return Image.fromarray(a.astype('uint8'))
def clean(im):r,g,b,a=im.split();im.putalpha(a.point(lambda v:0 if v<8 else v));return farbe(im)
if __name__=='__main__':
    a=sys.argv[sys.argv.index('--')+1:];out,md,names=a[0],a[1],a[2:];os.makedirs(out,exist_ok=True)
    for name in names:
        w,h=bau.SIZE[name.partition('_f')[0]];px=PX if md!='q' else 128;SZ=int((w+h)*.7071*px+190);SZ+=SZ%2;tmp=os.path.join(out,'_b%s.png'%name);sc,g=scene(px,SZ,SZ,(16 if md=='q' else 64));t,H,T,r,S=build(name);g.hide_render=False
        piv=bpy.data.objects.new('p',None);sc.collection.objects.link(piv)
        for o in H+[o for L in S for o in L]:o.parent=piv
        for L in S:show(L,False,False)
        # drehender Teil dreht um seine eigene Achse
        px_,py_=r.get('piv',(0,0));tp=bpy.data.objects.new('t',None);sc.collection.objects.link(tp);tp.location=(px_,py_,0)
        for o in T:o.parent=tp;o.matrix_parent_inverse.identity();o.location.x-=px_;o.location.y-=py_
        bpy.context.view_layer.update();ax,ay=SZ/2,SZ/2+.12*SZ
        def body(withT,ang=0,fr_=0,showA=False):
            tp.rotation_euler.z=-ang;bpy.context.view_layer.update();show(H,True);show(T,withT);[show(L,False,False) for L in S];S and show(S[fr_],showA,showA);im=shoot(sc,tmp);sh=shadow(sc,g,[o for o in H if not o.name.startswith('apron')]+(S[0] if S else []),piv,tmp,px)
            if T and withT:sh.alpha_composite(shadow(sc,g,T,tp,tmp,px,co=0))
            return clean(under(sh,im))
        if md=='q':
            im=body(bool(T),.9,max(0,len(S)-3),bool(S));W=Image.new('RGBA',im.size,(116,120,92,255));W.alpha_composite(im);W.convert('RGB').save(os.path.join(out,'b_%s.png'%name))
        else:
            M={};im=body(False);bb=crop([im]);im.crop(bb).save(os.path.join(out,'iso_%s.webp'%name),quality=90,alpha_quality=92,method=6);M['iso_'+name]=dict(w=bb[2]-bb[0],h=bb[3]-bb[1],ax=round(ax-bb[0],1),ay=round(ay-bb[1],1),px=px,g=2)
            if T:
                fr=[]
                for i in range(32):
                    tp.rotation_euler.z=-2*math.pi*i/32;bpy.context.view_layer.update();show(H,False,False);show(T,True);g.hide_render=True;fr.append(clean(shoot(sc,tmp)))
                bb=crop(fr);fw,fh=bb[2]-bb[0],bb[3]-bb[1];sh=Image.new('RGBA',(fw*32,fh))
                for i,f in enumerate(fr):sh.paste(f.crop(bb),(i*fw,0))
                sh.save(os.path.join(out,'iso_%s_t.webp'%name),quality=88,alpha_quality=92,method=6);M['iso_%s_t'%name]=dict(w=fw*32,h=fh,fw=fw,n=32,na=1,ax=round(ax-bb[0],1),ay=round(ay-bb[1],1),px=px,g=2)
            if S:
                fr=[];show(T,False,False);g.hide_render=True;show(H,True)
                for o in H:o.is_holdout=True
                for k in range(len(S)):
                    for i,L in enumerate(S):show(L,i==k,i==k)
                    fr.append(clean(shoot(sc,tmp)))
                M.update(sheet(out,'iso_%s_a'%name,fr,len(fr),ax,ay))
                for o in H:o.is_holdout=False
            if bau.SIZE[t]==(1,1) and t!='lfence':   # ohne Bodenfläche: für Mauerturm und Sandsackring
                sc,g=scene(px,SZ,SZ,64);_,H,T,r,S=build(name,True);piv=bpy.data.objects.new('p',None);sc.collection.objects.link(piv)
                for o in H:o.parent=piv
                show(T,False,False);M.update(sheet(out,'iso_%s_k'%name,[clean(shoot(sc,tmp))],1,ax,ay))
            json.dump(M,open(os.path.join(out,'b_'+name+'.meta.json'),'w'))
        if os.path.exists(tmp):os.remove(tmp)
        print('OK',name,flush=True)
