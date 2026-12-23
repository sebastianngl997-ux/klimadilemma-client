# Natur: Felsen je Klima und Kristalle. blender -b -P natur.py -- <ausgabe> <q|f> fels_gras fels_wueste fels_winter cry_n cry_r
import sys,os,math,json,bpy,bmesh,random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import kit
from mathutils import Vector,Matrix,noise
from render import scene,shoot,shadow,under,show
from rbau import crop,clean
from PIL import Image
T=os.environ.get('KK_TER','/tmp/claude-0/s/390339142346/scratchpad/ter')
a=sys.argv[sys.argv.index('--')+1:];out,md,names=a[0],a[1],a[2:]
def node(nt,t,**k):
    n=nt.nodes.new(t)
    for q,v in k.items():setattr(n,q,v)
    return n
def rockmat(tex,tint,sc,top,topc,tn=.62):
    m=bpy.data.materials.new('fels');m.use_nodes=True;nt=m.node_tree;L=nt.links.new;b=nt.nodes['Principled BSDF'];b.inputs['Roughness'].default_value=.92
    tc=node(nt,'ShaderNodeTexCoord');geo=node(nt,'ShaderNodeNewGeometry');mp=node(nt,'ShaderNodeMapping');mp.inputs['Scale'].default_value=(sc,)*3;L(geo.outputs['Position'],mp.inputs[0])
    t=node(nt,'ShaderNodeTexImage',projection='BOX',projection_blend=.25);t.image=bpy.data.images.load(os.path.join(T,tex+'.jpg'),check_existing=True);L(mp.outputs[0],t.inputs[0])
    mx=node(nt,'ShaderNodeMixRGB',blend_type='MULTIPLY');mx.inputs[0].default_value=1;mx.inputs[2].default_value=(*tint,1);L(t.outputs[0],mx.inputs[1])
    ao=node(nt,'ShaderNodeAmbientOcclusion',samples=8);ao.inputs['Distance'].default_value=.22;r=node(nt,'ShaderNodeMapRange');r.inputs[1].default_value=.25;r.inputs[2].default_value=.95;r.inputs[3].default_value=.28;L(ao.outputs['AO'],r.inputs[0]);m2=node(nt,'ShaderNodeMixRGB',blend_type='MULTIPLY');m2.inputs[0].default_value=1;L(mx.outputs[0],m2.inputs[1]);L(r.outputs[0],m2.inputs[2])
    # helle Bruchkanten
    bv=node(nt,'ShaderNodeBevel',samples=6);bv.inputs['Radius'].default_value=.03;d=node(nt,'ShaderNodeVectorMath',operation='DOT_PRODUCT');L(bv.outputs[0],d.inputs[0]);L(geo.outputs['Normal'],d.inputs[1]);k=node(nt,'ShaderNodeMapRange');k.inputs[1].default_value=.98;k.inputs[2].default_value=.86;k.inputs[4].default_value=.55;L(d.outputs['Value'],k.inputs[0]);m3=node(nt,'ShaderNodeMixRGB');L(k.outputs[0],m3.inputs[0]);L(m2.outputs[0],m3.inputs[1]);m3.inputs[2].default_value=(*[min(1,c*1.0) for c in topc[1]],1)
    c=m3.outputs[0]
    # Bewuchs, Staub oder Schnee auf flachen Stellen
    s=node(nt,'ShaderNodeSeparateXYZ');L(geo.outputs['Normal'],s.inputs[0]);nz=node(nt,'ShaderNodeTexNoise');nz.inputs['Scale'].default_value=5;nz.inputs['Detail'].default_value=8;nz.inputs['Roughness'].default_value=.7;L(geo.outputs['Position'],nz.inputs[0]);ad=node(nt,'ShaderNodeMath',operation='MULTIPLY_ADD');L(nz.outputs[0],ad.inputs[0]);ad.inputs[1].default_value=.9;L(s.outputs[2],ad.inputs[2]);r2=node(nt,'ShaderNodeMapRange');r2.inputs[1].default_value=tn+.45;r2.inputs[2].default_value=tn+.62;r2.inputs[4].default_value=top;L(ad.outputs[0],r2.inputs[0]);m4=node(nt,'ShaderNodeMixRGB');L(r2.outputs[0],m4.inputs[0]);L(c,m4.inputs[1]);m4.inputs[2].default_value=(*topc[0],1);L(m4.outputs[0],b.inputs['Base Color'])
    bw=node(nt,'ShaderNodeRGBToBW');L(t.outputs[0],bw.inputs[0]);bp=node(nt,'ShaderNodeBump');bp.inputs['Strength'].default_value=.8;bp.inputs['Distance'].default_value=.03;L(bw.outputs[0],bp.inputs['Height']);L(bp.outputs[0],b.inputs['Normal']);return m
def stone(R,x,y,z,sx,sy,sz,m,lay=0,lean=0):
    """kantiger Naturstein: konvexe Hülle, unterteilt, mit Rauschen und Schichtung verwittert"""
    bm=bmesh.new()
    for i in range(R.randint(15,24)):
        v=Vector((R.gauss(0,1),R.gauss(0,1),R.gauss(0,1))).normalized();v=Vector([math.copysign(abs(c)**.62,c) for c in v]);bm.verts.new((v.x*sx*R.uniform(.82,1),v.y*sy*R.uniform(.82,1),v.z*sz*R.uniform(.85,1)))
    r=bmesh.ops.convex_hull(bm,input=bm.verts);bmesh.ops.delete(bm,geom=[v for v in bm.verts if not v.link_faces],context='VERTS');bmesh.ops.triangulate(bm,faces=bm.faces)
    s=max(sx,sy,sz)
    for _ in range(5):
        E=[e for e in bm.edges if e.calc_length()>max(.035,s*.05)]
        if not E:break
        bmesh.ops.subdivide_edges(bm,edges=E,cuts=1);bmesh.ops.triangulate(bm,faces=bm.faces)
    o=Vector((R.uniform(0,50),)*3);bm.normal_update()
    for v in bm.verts:
        p=v.co+o;n=v.normal.copy();d=noise.noise(p*3/s*.6)*.09*s+noise.noise(p*9/s*.6)*.045*s+(abs(noise.noise(p*5/s*.6))-.2)*-.06*s
        if lay:d+=(((v.co.z+noise.noise(p*2)*.05)/lay)%1>.72)*-.035*s*(1-abs(n.z))
        v.co+=n*d
    a_=R.uniform(0,6.28);M=Matrix.Translation((x,y,z))@Matrix.Rotation(R.uniform(-lean,lean),4,'X')@Matrix.Rotation(R.uniform(-lean,lean),4,'Y')@Matrix.Rotation(a_,4,'Z');bm.transform(M)
    me=bpy.data.meshes.new('s');bm.to_mesh(me);bm.free();ob=bpy.data.objects.new('s',me);bpy.context.scene.collection.objects.link(ob);me.materials.append(m);return ob
THM={'gras':('rock_face_03',(.80,.86,.92),.8,.9,((.075,.10,.028),(.52,.48,.42)),.62),'wueste':('cliff_side',(1.02,.92,.80),.42,.55,((.62,.42,.24),(.72,.48,.28)),.66),'winter':('rock_face_03',(.62,.74,.92),.8,1,((.82,.87,.94),(.5,.53,.58)),.38)}
def fels(th):
    t=THM[th];L=[]
    for kd,n in(('low',6),('peak',6)):
        for i in range(n):
            R=random.Random(i*17+(900 if kd=='peak' else 5));O=[];m=bpy.data.materials.get('fels_'+th) or rockmat(*t);m.name='fels_'+th;lay=.16 if th!='gras' else .22
            if kd=='low':
                k=R.randint(2,4);O.append(stone(R,0,0,.1,R.uniform(.26,.4),R.uniform(.24,.34),R.uniform(.2,.34),m,lay,.25))
                for j in range(k):a_=R.uniform(0,6.28);s=R.uniform(.07,.19);O.append(stone(R,math.cos(a_)*.42,math.sin(a_)*.42,s*.35,s*1.2,s,s*.9,m,0,.4))
                for j in range(9):a_=R.uniform(0,6.28);d=R.uniform(.35,.68);s=R.uniform(.02,.05);O.append(stone(R,math.cos(a_)*d,math.sin(a_)*d,s*.4,s*1.3,s,s,m))
            else:
                h=R.uniform(.62,1.05);O.append(stone(R,-.05,.05,h*.42,.46,.42,h*.62,m,lay,.12));O.append(stone(R,.3,-.22,h*.22,.33,.36,h*.42,m,lay,.2));O.append(stone(R,-.3,-.3,h*.14,.32,.26,h*.32,m,lay,.2));O.append(stone(R,.28,.32,h*.18,.28,.3,h*.36,m,lay,.2))
                for j in range(12):a_=R.uniform(0,6.28);d=R.uniform(.5,.86);s=R.uniform(.03,.12);O.append(stone(R,math.cos(a_)*d,math.sin(a_)*d,s*.3,s*1.3,s,s*.9,m,0,.3))
            L.append((kd+str(i),O))
    return L
def gem(rich):
    m=bpy.data.materials.new('gem');m.use_nodes=True;nt=m.node_tree;L=nt.links.new;b=nt.nodes['Principled BSDF'];b.inputs['Roughness'].default_value=.13;b.inputs['Coat Weight'].default_value=.6;b.inputs['Coat Roughness'].default_value=.04
    C=((.002,.02,.11),(.006,.13,.52),(.16,.62,.95)) if rich else ((.10,.03,.002),(.56,.22,.008),(.95,.66,.14))
    tc=node(nt,'ShaderNodeUVMap');s=node(nt,'ShaderNodeSeparateXYZ');L(tc.outputs[0],s.inputs[0]);nz=node(nt,'ShaderNodeTexNoise');nz.inputs['Scale'].default_value=9;nz.inputs['Detail'].default_value=4;g=node(nt,'ShaderNodeNewGeometry');L(g.outputs['Position'],nz.inputs[0]);ad=node(nt,'ShaderNodeMath',operation='MULTIPLY_ADD');L(nz.outputs[0],ad.inputs[0]);ad.inputs[1].default_value=.5;su=node(nt,'ShaderNodeMath',operation='SUBTRACT');L(s.outputs[1],su.inputs[0]);su.inputs[1].default_value=.25;L(su.outputs[0],ad.inputs[2])
    r=node(nt,'ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].color=(*C[0],1);e[1].color=(*C[2],1);e[1].position=1;q=e.new(.45);q.color=(*C[1],1);L(ad.outputs[0],r.inputs[0]);L(r.outputs[0],b.inputs['Base Color']);L(r.outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=.16;return m
def shard(R,x,y,w,h,ax,ay,m,n=6):
    """Kristallnadel mit angeschliffener Spitze; UV.y = Höhe (Farbverlauf)"""
    bm=bmesh.new();uv=bm.loops.layers.uv.new('uv');rs=[R.uniform(.78,1.18) for _ in range(n)];tp=R.uniform(.66,.8);tx,ty=R.uniform(-.35,.35)*w,R.uniform(-.35,.35)*w
    A=[bm.verts.new((math.cos(i*6.2832/n)*w*.8*rs[i],math.sin(i*6.2832/n)*w*.8*rs[i],-.08)) for i in range(n)];B=[bm.verts.new((math.cos(i*6.2832/n)*w*rs[i],math.sin(i*6.2832/n)*w*rs[i],h*(tp+R.uniform(-.09,.09)))) for i in range(n)];t=bm.verts.new((tx,ty,h))
    F=[bm.faces.new((A[i],A[(i+1)%n],B[(i+1)%n],B[i])) for i in range(n)]+[bm.faces.new((B[i],B[(i+1)%n],t)) for i in range(n)]
    for f in F:
        for l in f.loops:l[uv].uv=(0,max(0,l.vert.co.z/h))
    bm.transform(Matrix.Translation((x,y,0))@Matrix.Rotation(ax,4,'X')@Matrix.Rotation(ay,4,'Y')@Matrix.Rotation(R.uniform(0,6),4,'Z'));me=bpy.data.meshes.new('k');bm.to_mesh(me);bm.free();ob=bpy.data.objects.new('k',me);bpy.context.scene.collection.objects.link(ob);me.materials.append(m)
    b=ob.modifiers.new('b','BEVEL');b.width=w*.07;b.segments=1;return ob
def cry(rich):
    m=gem(rich);rm=rockmat('rock_face_03',(.55,.55,.6),.8,.0,((0,0,0),(.4,.38,.36)));L=[]
    for lv,cnt,hh in((0,(4,6),(.1,.2)),(1,(8,11),(.14,.32)),(2,(13,17),(.18,.46))):
        for i in range(5):
            R=random.Random(lv*50+i+(7 if rich else 0));O=[];ce=[(R.uniform(-.28,.28),R.uniform(-.28,.28)) for _ in range(1+lv)]
            for j in range(R.randint(*cnt)):
                cx,cy=ce[j%len(ce)];a_=R.uniform(0,6.28);d=abs(R.gauss(0,.15));x=cx+math.cos(a_)*d;y=cy+math.sin(a_)*d;h=R.uniform(*hh)*(1.15-min(.5,d*1.6))*(1.12 if rich else .95);w=h*R.uniform(.14,.2)*(1 if rich else 1.45);t=min(.75,d*2.6+.08);O.append(shard(R,x,y,max(.022,w),h,-math.sin(a_)*t,math.cos(a_)*t,m,6 if rich else 5))
            for j in range(6+lv*3):a_=R.uniform(0,6.28);d=R.uniform(.1,.48);s=R.uniform(.018,.05);O.append(stone(R,math.cos(a_)*d,math.sin(a_)*d,s*.3,s*1.3,s,s*.8,rm))
            L.append(('c%d%d'%(lv,i),O))
    R=random.Random(99+rich);O=[]
    for j in range(34):
        a_=j*2.4;d=.04+.62*(j/34)**.8;h=(1.35-d*1.35)*R.uniform(.8,1.1);w=(.15-d*.13)*R.uniform(.8,1.15);t=d*.85;O.append(shard(R,math.cos(a_)*d,math.sin(a_)*d,max(.03,w),max(.14,h),-math.sin(a_)*t,math.cos(a_)*t,m,6))
    for j in range(26):a_=R.uniform(0,6.28);d=R.uniform(.45,.95);s=R.uniform(.03,.12);O.append(stone(R,math.cos(a_)*d,math.sin(a_)*d,s*.3,s*1.3,s,s*.8,rm))
    L.append(('src',O));return L
for nm in names:
    k,v=nm.split('_');PX=128;SZ=448;sc,g=scene(PX,SZ,SZ,48 if md=='f' else 14);L=fels(v) if k=='fels' else cry(v=='r');g.visible_camera=True;g.is_holdout=True;tmp=os.path.join(out,'_n%s.png'%nm);piv=bpy.data.objects.new('p',None);sc.collection.objects.link(piv);M={};fr=[]
    for _,O in L:
        for o in O:o.parent=piv
    LA=L
    if md=='q':L=L[::3]+L[-1:]
    for q,O in L:
        for _,P in LA:show(P,P is O,P is O)
        g.visible_camera=True;im=clean(shoot(sc,tmp));g.visible_camera=False;im=clean(under(shadow(sc,g,O,piv,tmp,PX,.5,.6),im));fr.append((q,im));print(nm,q,flush=True)
    if md=='q':
        W=Image.new('RGBA',(SZ*4,SZ*((len(fr)+3)//4)),(96,98,62,255))
        for i,(q,im) in enumerate(fr):W.alpha_composite(im,((i%4)*SZ,(i//4)*SZ))
        W.convert('RGB').save(os.path.join(out,'n_%s.png'%nm))
    else:
        x=0;h=0;R_=[]
        for q,im in fr:
            bb=im.split()[3].getbbox();R_.append((q,im.crop(bb),SZ/2-bb[0],SZ/2+.12*SZ-bb[1]))
        key='iso_%s'%nm;W=sum(r[1].width+2 for r in R_);H=max(r[1].height for r in R_);S=Image.new('RGBA',(W,H));F=[]
        for q,im,ax,ay in R_:S.paste(im,(x,0));F.append([q,x,im.width,im.height,round(ax,1),round(ay,1)]);x+=im.width+2
        S.save(os.path.join(out,key+'.webp'),quality=88,alpha_quality=90,method=6);json.dump({key:dict(w=W,h=H,px=PX,g=2,f=F)},open(os.path.join(out,'n_%s.meta.json'%nm),'w'))
    os.remove(tmp);print('OK',nm,flush=True)
