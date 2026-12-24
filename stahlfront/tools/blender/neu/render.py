# Fahrzeugmodelle -> Richtungsblätter fürs Spiel oder Vorschau
#   blender -b -P render.py -- <ausgabe> <n Richtungen|p> <name[_f0|_f1]> ...      p = große Vorschau
import sys,os,math,json,bpy
import numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import kit
from mathutils import Vector
from PIL import Image,ImageFilter
from mathutils import Matrix
SUN=(.40,.46,-.76)
BIG={'bm_f0':(500,128),'bm_f1':(500,128),'mgen':(430,128),'jugg':(430,128),'tunnel':(440,128),'arty_f0':(410,128),'arty_f1':(410,128),'mcv_f0':(410,128),'mcv_f1':(410,128),'carr':(420,104),'hcar':(380,112)}
def _dn():
    try:bpy.context.scene.cycles.denoiser='OPENIMAGEDENOISE';return os.environ.get('DN','1')=='1'
    except Exception:return False
DN=bpy.app.version>=(4,1) and _dn();SPP=int(os.environ.get('SPP','0'));THR=int(os.environ.get('THR','0'))
print('OIDN',DN)
def scene(px,W,H,spp):
    bpy.ops.wm.read_factory_settings(use_empty=True);kit.MATS.clear();sc=bpy.context.scene;sc.render.engine='CYCLES';c=sc.cycles;c.samples=SPP or spp;c.use_denoising=DN;c.max_bounces=int(os.environ.get('MB','3'));c.use_adaptive_sampling=True;c.adaptive_threshold=.03
    sc.render.use_persistent_data=True;sc.view_settings.look='None';
    if DN:c.denoiser='OPENIMAGEDENOISE';c.denoising_input_passes='RGB_ALBEDO_NORMAL';c.denoising_prefilter='FAST'
    if THR:sc.render.threads_mode='FIXED';sc.render.threads=THR
    sc.render.film_transparent=True;sc.render.image_settings.color_mode='RGBA';sc.view_settings.view_transform='Standard';sc.render.filter_size=1.2
    sc.render.resolution_x=W;sc.render.resolution_y=H;cam=bpy.data.cameras.new('c');cam.type='ORTHO';cam.ortho_scale=max(W,H)/(px);co=bpy.data.objects.new('c',cam);sc.collection.objects.link(co);sc.camera=co
    co.rotation_euler=(math.radians(60),0,math.radians(45));look=Vector((-1,1,0)).normalized()*math.cos(math.radians(30))+Vector((0,0,-.5));co.location=-look*40;cam.shift_y=.12
    s=bpy.data.lights.new('s','SUN');s.energy=5.6;s.angle=.03;s.color=(1,.95,.86);so=bpy.data.objects.new('s',s);sc.collection.objects.link(so);so.rotation_euler=Vector(SUN).to_track_quat('-Z','Y').to_euler()
    f=bpy.data.lights.new('f','SUN');f.energy=.55;f.angle=.6;f.color=(1,.97,.92);f.use_shadow=False;fo=bpy.data.objects.new('f',f);sc.collection.objects.link(fo);fo.rotation_euler=Vector((-.75,.35,-.5)).to_track_quat('-Z','Y').to_euler()
    w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;b=w.node_tree.nodes['Background'];b.inputs[0].default_value=(.62,.62,.6,1);b.inputs[1].default_value=.55
    bpy.ops.mesh.primitive_plane_add(size=40);g=bpy.context.object;g.name='boden';g.visible_camera=False;gm=bpy.data.materials.new('g');gm.use_nodes=True;gm.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.13,.11,.075,1);g.data.materials.append(gm);return sc,g
def rahmen(sc):
    """nur den Bildausschnitt rechnen, in dem etwas zu sehen ist"""
    from bpy_extras.object_utils import world_to_camera_view as wc
    X=[];Y=[]
    for o in sc.objects:
        if o.type in('MESH','CURVE') and not o.hide_render and o.visible_camera and not o.is_holdout and o.name!='boden':
            for c in o.bound_box:
                v=wc(sc,sc.camera,o.matrix_world@Vector(c));X.append(v.x);Y.append(v.y)
    r=sc.render;r.use_border=bool(X)
    if X:
        q=lambda v:min(1,max(0,v));m=.012;r.border_min_x=q(min(X)-m);r.border_max_x=q(max(X)+m);r.border_min_y=q(min(Y)-m);r.border_max_y=q(max(Y)+m)
        if r.border_max_x-r.border_min_x<.02 or r.border_max_y-r.border_min_y<.02:r.use_border=False
def scharf(im,k=.55):
    """feine Oberflächenstruktur nach dem Entrauschen betonen (ohne Saum am Rand)"""
    a=np.asarray(im).astype(np.float32);al=a[...,3:]/255;bl=lambda x:np.asarray(Image.fromarray(x.clip(0,255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.0))).astype(np.float32)
    w=bl(np.repeat(al*255,3,2))/255;m=bl(a[...,:3]*al)/np.maximum(w,.02);d=(a[...,:3]-m)*(al>.5)*(w>.5);a[...,:3]=(a[...,:3]+d.clip(-26,26)*k).clip(0,255);return Image.fromarray(a.astype('uint8'))
def shoot(sc,tmp):
    bpy.context.view_layer.update();rahmen(sc);sc.render.filepath=tmp;bpy.ops.render.render(write_still=True);im=Image.open(tmp).convert('RGBA');im.load();return scharf(im) if sc.cycles.use_denoising else im
def shadow(sc,g,L,piv,tmp,px,op=.62,co=.5,anim=False):
    """Bodenschatten: Modell entlang der Sonne auf z=0 geschert (Schlagschatten) und senkrecht (Kontaktschatten); zurück als weiche Maske"""
    L=[o for o in L if not(anim and o.hide_render)];m=bpy.data.materials.get('blk')
    if not m:
        m=bpy.data.materials.new('blk');m.use_nodes=True;nt=m.node_tree;e=nt.nodes.new('ShaderNodeEmission');e.inputs[0].default_value=(0,0,0,1);tc=nt.nodes.new('ShaderNodeTexCoord');sp=nt.nodes.new('ShaderNodeSeparateXYZ');lt=nt.nodes.new('ShaderNodeMath');lt.operation='LESS_THAN';lt.inputs[1].default_value=.0035;tr=nt.nodes.new('ShaderNodeBsdfTransparent');mx=nt.nodes.new('ShaderNodeMixShader');nt.links.new(tc.outputs['Object'],sp.inputs[0]);nt.links.new(sp.outputs[2],lt.inputs[0]);nt.links.new(lt.outputs[0],mx.inputs[0]);nt.links.new(e.outputs[0],mx.inputs[1]);nt.links.new(tr.outputs[0],mx.inputs[2]);nt.links.new(mx.outputs[0],nt.nodes['Material Output'].inputs[0])   # Gischt auf z=0 wirft keinen Schatten
    vl=sc.view_layers[0];vl.material_override=m;n=sc.cycles.samples;sc.cycles.samples=6;sc.cycles.use_denoising=False;st=[(o,o.matrix_parent_inverse.copy(),o.visible_camera,o.hide_render) for o in L];gh=g.hide_render;g.hide_render=True;hid=[(o,o.hide_render) for o in sc.objects if o.type in('MESH','CURVE') and o not in L]
    for o,_ in hid:o.hide_render=True
    M=[];PI=piv.matrix_world.inverted()
    for sx,sy,bl,q in((SUN[0]/-SUN[2],SUN[1]/-SUN[2],px*.012,op),(.12,.14,px*.045,co)):
        P=Matrix(((1,0,sx,0),(0,1,sy,0),(0,0,.0005,0),(0,0,0,1)))
        for o,w,_,_ in st:o.hide_render=False;o.visible_camera=True;o.matrix_parent_inverse=PI@P@piv.matrix_world@w
        a=shoot(sc,tmp).split()[3].filter(ImageFilter.GaussianBlur(bl));M.append((a,q))
    for o,w,c,h in st:o.matrix_parent_inverse=w;o.visible_camera=c;o.hide_render=h
    for o,h in hid:o.hide_render=h
    g.hide_render=gh;sc.cycles.samples=n;sc.cycles.use_denoising=DN;vl.material_override=None
    A=[p.point(lambda v,q=q:int(v*q)) for p,q in M];from PIL import ImageChops
    al=ImageChops.screen(A[0],A[1]);im=Image.new('RGBA',al.size,(14,12,10,0));im.putalpha(al);return im
def under(sh,im):b=sh.copy();b.alpha_composite(im);return b
def show(L,cam,shadow=True):
    for o in L:
        o.visible_camera=cam;o.hide_render=not(cam or shadow)
t0=lambda n:n.partition('_f')[0]
def build(name):
    import units,inf,sold,schiffe,wasser
    t,_,f=name.partition('_f');kit.style({'0':'A','1':'G','':units.STY.get(t,'A')}[f]);H=kit.group([]);T=[];B=[]
    r=units.V[t](T,B) or {}
    if 'anim' not in r:H=kit.fuse(H)
    if 'cargo' in r:r['cargo']=[kit.fuse(c) for c in r['cargo']]
    return H,kit.fuse(T),kit.fuse(B),r
if __name__=='__main__':
    a=sys.argv[sys.argv.index('--')+1:];out,nd,names=a[0],a[1],a[2:];os.makedirs(out,exist_ok=True)
    for name in names:
        tmp=os.path.join(out,'_%s.png'%name)
        if nd=='i':   # Vorschau Infanterie: vier Haltungen
            sc,g=scene(300,300,300,12);H,T,B,r=build(name);piv=bpy.data.objects.new('p',None);sc.collection.objects.link(piv);W=Image.new('RGBA',(1200,300),(116,120,92,255))
            for o in H:o.parent=piv
            piv.scale=[r['s']*1.7]*3
            for k,(d,p) in enumerate(((.6,0),(1.2,2),(.3,7),(2.6,8))):r['anim'](p,9);piv.rotation_euler.z=-d;im=shoot(sc,tmp);W.alpha_composite(under(shadow(sc,g,H,piv,tmp,300,anim=True),im),(k*300,0))
            W.convert('RGB').save(os.path.join(out,'i_%s.png'%name));os.remove(tmp);print('OK',name);continue
        if nd=='p':
            PP=int(os.environ.get('PP','360'));sc,g=scene(PP,560,470,24);H,T,B,r=build(name);piv=bpy.data.objects.new('p',None);sc.collection.objects.link(piv)
            for o in H+T+B:o.parent=piv
            piv.scale=[r.get('s',1)]*3
            if r.get('air'):g.hide_render=True
            if 'anim' in r:r['anim'](1,r['na'])
            ims=[]
            for d in(.35,2.0,4.1):
                piv.rotation_euler.z=-d;bpy.context.view_layer.update();im=shoot(sc,tmp);ims.append(im if r.get('air') else under(shadow(sc,g,H+T+B,piv,tmp,PP,*((.42,.3) if r.get('sea') else (.62,.5)),anim='anim' in r),im))
            W=Image.new('RGBA',(sum(i.width for i in ims),ims[0].height),(24,62,92,255) if r.get('sea') else (116,120,92,255));x=0
            for i in ims:W.alpha_composite(i,(x,0));x+=i.width
            W.convert('RGB').save(os.path.join(out,'p_%s.png'%name));os.remove(tmp);print('OK',name);continue
        if nd=='q':
            sc,g=scene(230 if name not in('carr','hcar') else 125,400,360,24);H,T,B,r=build(name);piv=bpy.data.objects.new('p',None);sc.collection.objects.link(piv)
            for o in H+T+B:o.parent=piv
            piv.scale=[r.get('s',1)]*3;ims=[]
            if 'anim' in r:r['anim'](1,r['na'])
            if r.get('air'):g.hide_render=True
            C=[o for c in r.get('cargo',[]) for o in c]
            for o in C:o.parent=piv
            if r.get('cut'):g.visible_camera=True;g.is_holdout=True
            for k,d in enumerate((.5,3.4)):
                if 'dp' in r:r['anim'](r['dp'][0]+(0 if k==0 else r['dp'][1]-1-(3 if r.get('cut') else 0)),0)
                for i,c in enumerate(r.get('cargo',[])):
                    for o in c:o.hide_render=i!=(4 if k==0 else 1)
                piv.rotation_euler.z=-d;bpy.context.view_layer.update();im=shoot(sc,tmp);ims.append(im if r.get('air') or r.get('sea') else under(shadow(sc,g,H+T+B,piv,tmp,230,anim='anim' in r),im))
            W=Image.new('RGBA',(800,360),(70,100,120,255) if r.get('sea') else (116,120,92,255));W.alpha_composite(ims[0],(0,0));W.alpha_composite(ims[1],(400,0));W.convert('RGB').save(os.path.join(out,'q_%s.png'%name));os.remove(tmp);print('OK',name,flush=True);continue
        INF=t0(name) in __import__('inf').W or t0(name)=='dog';N=16 if INF else int(nd);SZ,PX=(220,224) if INF else BIG.get(name,(360,128));sc,g=scene(PX,SZ,SZ,40);H,T,B,r=build(name);C=r.get('cargo',[]);NA=r.get('na',1);px,py=r.get('piv',(0,0));piv=bpy.data.objects.new('p',None);sc.collection.objects.link(piv)
        for o in H+T+B+[o for c in C for o in c]:o.parent=piv;o.location.x-=px;o.location.y-=py
        s=r.get('s',1);piv.scale=(s,s,s);nosh=r.get('air') or r.get('sea');ax,ay=SZ/2,SZ/2+.12*SZ;S={}
        def run(key,rows,setup,N=N):
            fr=[]
            if os.environ.get('NUR') and key[-3:]!=os.environ['NUR']:return
            for p in range(rows):
                setup(p)
                for i in range(N):
                    piv.rotation_euler.z=-2*math.pi*i/N;bpy.context.view_layer.update();im=shoot(sc,tmp)
                    if key[-2:] in('_v','vd') and not r.get('air') and not r.get('nosh'):im=under(shadow(sc,g,H+T,piv,tmp,PX,*((.42,.3) if r.get('sea') else (.62,.5)),anim='anim' in r),im)
                    r_,g_,b_,al=im.split();im.putalpha(al.point(lambda v:0 if v<10 else v));fr.append(im)
            S[key]=(fr,rows,N)
        def hull(p):
            for c in C:show(c,False,False)
            show(H,True);show(T,False);show(B,False,False);g.hide_render=bool(r.get('air'));g.visible_camera=bool(r.get('cut'));g.is_holdout=bool(r.get('cut'))
            if 'anim' in r:r['anim'](p,NA)
        def tur(p):show(H,False,False);show(T,True);show(B,True);g.hide_render=True
        dp=r.get('dp')
        run('unit_%s_v'%name,r.get('walk',1) if dp else NA,hull)
        if dp:run('unit_%s_vd'%name,dp[1],lambda p:hull(dp[0]+p),16)
        if T:run('unit_%s_vt'%name,1,tur)
        if C:
            def carg(p):
                show(H,True);g.hide_render=True
                for o in H:o.is_holdout=True
                for i,c in enumerate(C):show(c,i==p,False)
            run('unit_%s_vc'%name,len(C),carg)
        M={}
        for key,(fr,rows,n_) in S.items():
            bb=None
            for im in fr:
                b=im.split()[3].getbbox()
                if b:bb=b if not bb else(min(bb[0],b[0]),min(bb[1],b[1]),max(bb[2],b[2]),max(bb[3],b[3]))
            if min(bb[0],bb[1],SZ-bb[2],SZ-bb[3])<1:print('RAND',key,bb,flush=True)
            bb=(max(0,bb[0]-1),max(0,bb[1]-1),min(SZ,bb[2]+1),min(SZ,bb[3]+1));fw,fh=bb[2]-bb[0],bb[3]-bb[1]
            sh=Image.new('RGBA',(fw*n_,fh*rows))
            for k,im in enumerate(fr):sh.paste(im.crop(bb),((k%n_)*fw,(k//n_)*fh))
            sh.save(os.path.join(out,key+'.webp'),quality=88,alpha_quality=92,method=6)
            M[key]=dict(w=fw*n_,h=fh,na=rows,n=n_,fw=fw,ax=round(ax-bb[0],1),ay=round(ay-bb[1],1),px=PX,g=2,**({'air':1} if r.get('air') else {}))
        json.dump(M,open(os.path.join(out,name+'.meta.json'),'w'));os.remove(tmp);print('OK',name,M,flush=True)
