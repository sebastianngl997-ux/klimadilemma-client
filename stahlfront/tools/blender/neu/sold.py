# Infanterie aus echten Menschenmodellen: Microsoft Rocketbox (MIT-Lizenz, github.com/microsoft/microsoft-rocketbox).
# Figur + Laufbewegung laden, Uniform umfärben, Waffe in beide Hände legen (IK), je Haltung ein fertiges Netz.
# Haltungen: 0 steht, 1-6 läuft, 7 Anschlag, 8 liegt. Maße in Metern, SC = Feldkanten je Meter
from kit import *
import kit,glob
from units import V,G,STY
import inf
from inf import gun,rod,v3,ik,W,NA
SC=float(os.environ.get('KK_INF','.16'))
RB=os.environ.get('KK_RB','/home/user/microsoft/microsoft-rocketbox/Assets/')
TEAM=(.02,.085,.62)
#  Einheit: (Figur, {Materialteil: (Farbe, Entsättigung, Verstärkung)})
OL=(.36,.33,.20);DK=(.17,.15,.15);TN=(.44,.37,.25)
F={
 'rifle0':('Military_Male_01',dict(body=(OL,.85,1.5),equipment=(TN,.85,1.35),helmet=(TEAM,1,1.7))),
 'rifle1':('Police_Female_01',dict(body=((.42,.33,.30),.7,2.2),equipment=((.40,.36,.33),.7,2.2),helmet=(TEAM,1,6.0))),
 'grena0':('Military_Male_03',dict(body=(OL,.85,1.5),equipment=(TN,.85,1.35),helmet=(TEAM,1,1.7))),
 'grena1':('Police_Female_01',dict(body=((.42,.33,.30),.7,2.2),equipment=((.40,.36,.33),.7,2.2),helmet=(TEAM,1,6.0))),
 'rocket0':('Military_Male_04',dict(body=(OL,.85,1.5),equipment=(TN,.85,1.35),helmet=(TEAM,1,1.7))),
 'rocket1':('Police_Male_02',dict(body=((.42,.33,.30),.7,2.2),equipment=((.40,.36,.33),.7,2.2),helmet=(TEAM,1,6.0))),
 'medic':('Military_Male_04',dict(body=(OL,.85,1.5),equipment=(TN,.85,1.35),helmet=((.85,.85,.82),1,3.4))),
 'eng0':('Construction_Male_07',{}),'eng1':('Construction_Male_03',{}),
 'spy':('Medical_Male_03',dict(body=((.10,.105,.13),1,.32))),
 'hero':('Police_Male_04',dict(body=((.5,.47,.42),.6,2.0),equipment=((.5,.45,.38),.6,2.0))),
 'flame':('Fire_Male_07',dict(body=((.42,.36,.28),.8,1.1),helmet=(TEAM,1,2.2))),
 'cyborg':('Police_Female_01',dict(body=((.30,.32,.35),1,2.4),equipment=((.42,.44,.47),1,2.8),helmet=((.45,.46,.48),1,5.0),head=((.4,.42,.45),1,1)))}
def bild(p,fn):
    n=p.replace('\\','/').split('/')[-1].lower();D=RB+f'Avatars/Professions/{fn}/Textures/';q=[x for x in os.listdir(D) if x.lower()==n];return bpy.data.images.load(D+q[0],check_existing=True) if q else None
def _mat(o,tint,metal,fn):
    """Uniformstoff: Fototextur (Farbe, Falten) umgefärbt, matt"""
    for i,m in enumerate(o.data.materials):
        teil=m.name.split('.')[0].split('_',1)[1];ims={}
        for t in m.node_tree.nodes:
            if t.type=='TEX_IMAGE' and t.image:
                p=t.image.filepath.lower();ims['n' if 'normal' in p else 's' if 'specular' in p else 'c']=bild(t.image.filepath,fn)
        ims={k:v for k,v in ims.items() if v}
        n=bpy.data.materials.new('S_'+teil);n.use_nodes=True;nt=n.node_tree;L=nt.links;b=nt.nodes['Principled BSDF'];b.inputs['Roughness'].default_value=.8 if not metal else .42;b.inputs['Metallic'].default_value=metal*.8;b.inputs['Specular IOR Level'].default_value=.3
        if 'c' in ims:
            c=nt.nodes.new('ShaderNodeTexImage');c.image=ims['c'];out=c.outputs[0]
            k=next((v for q,v in tint.items() if q in teil),None)
            if k:
                bw=nt.nodes.new('ShaderNodeRGBToBW');L.new(out,bw.inputs[0]);mx=nt.nodes.new('ShaderNodeMixRGB');mx.inputs[0].default_value=k[1];L.new(out,mx.inputs[1]);L.new(bw.outputs[0],mx.inputs[2])
                mu=nt.nodes.new('ShaderNodeVectorMath');mu.operation='MULTIPLY';L.new(mx.outputs[0],mu.inputs[0]);mu.inputs[1].default_value=[q*k[2]*2.2 for q in k[0]];out=mu.outputs[0]
                if 'Police' in fn and 'helmet' not in teil:   # helle Schriftzüge verschwinden im Stoff
                    mu.inputs[0].default_value;mn=nt.nodes.new('ShaderNodeMixRGB');mn.blend_type='DARKEN';mn.inputs[0].default_value=1;L.new(mx.outputs[0],mn.inputs[1]);mn.inputs[2].default_value=(.085,.085,.085,1);L.new(mn.outputs[0],mu.inputs[0])
            L.new(out,b.inputs['Base Color'])
            if 'opacity' in teil:L.new(c.outputs[1],b.inputs['Alpha'])
        if 'n' in ims:
            t=nt.nodes.new('ShaderNodeTexImage');t.image=ims['n'];t.image.colorspace_settings.name='Non-Color';nm=nt.nodes.new('ShaderNodeNormalMap');nm.inputs[0].default_value=1.6;L.new(t.outputs[0],nm.inputs[1]);L.new(nm.outputs[0],b.inputs['Normal'])
        o.data.materials[i]=n
def _fbx(p):
    a=set(bpy.data.objects);c=set(bpy.data.actions);bpy.ops.import_scene.fbx(filepath=p,use_custom_normals=True);return [o for o in bpy.data.objects if o not in a],[x for x in bpy.data.actions if x not in c]
RZ=Matrix.Rotation(math.pi/2,4,'Z')   # Modelle schauen nach -y, im Spiel nach +x
class Puppe:
    def __init__(s,name):
        fn,tint=F[name];N,_=_fbx(RB+f'Avatars/Professions/{fn}/Export/{fn}.fbx');s.arm=next(o for o in N if o.type=='ARMATURE');s.me=next(o for o in N if o.type=='MESH');_mat(s.me,tint,name=='cyborg',fn);s.A={};s.arm.animation_data_clear();s.m0=s.arm.matrix_world.copy()
        for o in N:o.hide_render=True
    def act(s,n):
        if n not in s.A:
            N,_=_fbx(glob.glob(RB+f'Animations/*/{n}.max.fbx')[0]);s.A[n]=next(o for o in N if o.type=='ARMATURE')
            for o in N:o.hide_render=True
        return s.A[n]
    def pose(s,anim,t):
        """Haltung aus der Bewegungsaufnahme (t=0..1): absolute Gelenkdrehungen übertragen, weil die Grundstellungen verschieden sind"""
        ar=s.arm
        for b in ar.pose.bones:b.rotation_mode='QUATERNION';b.matrix_basis=Matrix.Identity(4)
        ar.matrix_world=s.m0
        if anim:
            q=s.act(anim);a=q.animation_data.action;f0,f1=a.frame_range;f=f0+(f1-f0)*t;bpy.context.scene.frame_set(int(f),subframe=f%1);bpy.context.view_layer.update();ar.matrix_world=q.matrix_world.copy();PM={}
            for b in ar.data.bones:   # Eltern stehen vor ihren Kindern
                pb=ar.pose.bones[b.name];pa=b.parent;V_=(PM[pa.name]@pa.matrix_local.inverted()@b.matrix_local) if pa else b.matrix_local.copy()
                if b.name in q.pose.bones and not any(k in b.name for k in('Eye','Lip','lip','Cheek','brow','Mouth','Jaw','Tongue','Caninus')):
                    W_=q.pose.bones[b.name].matrix.to_quaternion().to_matrix().to_4x4();W_.translation=V_.translation;pb.matrix_basis=V_.inverted()@W_;PM[b.name]=W_
                else:PM[b.name]=V_
        bpy.context.view_layer.update();p=ar.matrix_world@ar.pose.bones['Bip01 Pelvis'].head;ar.matrix_world=Matrix.Translation((-p.x,-p.y,0))@ar.matrix_world;bpy.context.view_layer.update()
    def J(s,n):return RZ@(s.arm.matrix_world@s.arm.pose.bones['Bip01 '+n].head)
    def dreh(s,n,ax,w):
        """Knochen um eine Weltachse (Spielrichtung) drehen"""
        b=s.arm.pose.bones['Bip01 '+n];mw=s.arm.matrix_world;h=mw@b.head;R=Matrix.Rotation(w,4,RZ.inverted().to_3x3()@Vector(ax));b.matrix=mw.inverted()@(Matrix.Translation(h)@R@Matrix.Translation(-h))@mw@b.matrix;bpy.context.view_layer.update()
    def rumpf(s):
        p,n,l,r=s.J('Pelvis'),s.J('Neck'),s.J('L UpperArm'),s.J('R UpperArm');z=(n-p).normalized();y=(l-r);y=(y-z*y.dot(z)).normalized();x=y.cross(z);return Matrix.Translation(p)@Matrix((x,y,z)).transposed().to_4x4()
    def zeig(s,n,m,Z):
        """Knochen n so drehen, dass das Gelenk m Richtung Z zeigt"""
        b=s.arm.pose.bones['Bip01 '+n];mw=s.arm.matrix_world;iv=RZ.inverted();h=mw@b.head;d0=(mw@s.arm.pose.bones['Bip01 '+m].head)-h;d1=(iv@Z)-h;R=d0.rotation_difference(d1).to_matrix().to_4x4()
        b.matrix=mw.inverted()@(Matrix.Translation(h)@R@Matrix.Translation(-h))@mw@b.matrix;bpy.context.view_layer.update()
    def hand(s,q,P,pole):
        a,e,h=s.J(q+' UpperArm'),s.J(q+' Forearm'),s.J(q+' Hand');P=P+(e-P).normalized()*.07;kn,zi=ik(a,P,(e-a).length,(h-e).length,pole-a);s.zeig(q+' UpperArm',q+' Forearm',kn);s.zeig(q+' Forearm',q+' Hand',zi)
        for f in range(1,5):   # Finger schließen
            for k in('','1'):
                n='Bip01 %s Finger%d%s'%(q,f,k)
                if n in s.arm.pose.bones:b=s.arm.pose.bones[n];b.matrix_basis=b.matrix_basis@Matrix.Rotation(-.7,4,'Z')
        bpy.context.view_layer.update()
    def netz(s):
        s.me.hide_render=False;dg=bpy.context.evaluated_depsgraph_get();ev=s.me.evaluated_get(dg);me=bpy.data.meshes.new_from_object(ev);me.transform(RZ@s.me.matrix_world);s.me.hide_render=True;o=bpy.data.objects.new('fig',me);bpy.context.scene.collection.objects.link(o)
        for p in me.polygons:p.use_smooth=True
        return o
def figur(P,name,kind,p):
    aim,dead,walk=p==7,p==8,1<=p<=6;w=W[kind]
    kn=aim and kind in('grena','eng','medic')
    if walk:P.pose('m_run_neutral' if kind not in('spy','cyborg') else 'm_walk_neutral',(p-1)/6)
    elif kn:P.pose('m_crouch_idle',.3)
    elif aim:
        P.pose('m_walk_neutral',.02)
        for n in('Spine','Spine1'):P.dreh(n,(0,0,1),-.24)
        P.dreh('Neck',(0,0,1),.44)
    elif dead:P.pose(None,0)
    else:P.pose('m_idle_neutral_01',.2)
    B=P.rumpf();at=lambda *q:B@Vector(q);pe=B.translation;hz=pe.z;g=G()
    if dead:P.dreh('R Thigh',(0,1,0),-.5);P.dreh('R Calf',(0,1,0),.9);P.dreh('L UpperArm',(1,0,0),.7)
    # Waffe und Hände
    ph=2*math.pi*(p-1)/6;M=None;hr=hl=None
    if w in('rifle','sniper','flame','gatl'):
        if aim:M=Matrix.Translation(v3(.24,-.13,hz+(.47 if w not in('flame','gatl') else .16)))
        else:M=B@Matrix.Translation((.25,-.17,.17))@Matrix.Rotation(.72 if w!='gatl' else .15,4,'Z')@Matrix.Rotation(.34 if w!='gatl' else .12,4,'Y')
        hr,hl=M@v3(-.02,0,-.07),M@v3(.33,0,-.03)
    elif w=='rocket':
        M=(Matrix.Translation(v3(.05,-.19,hz+.62)) if aim else B@Matrix.Translation((.02,-.21,.62))@Matrix.Rotation(-.2,4,'Y'));hr,hl=M@v3(.16,0,-.1),(M@v3(.36,.04,-.06) if aim else None)
    elif w=='pistol' and aim:M=Matrix.Translation(v3(.6,-.04,hz+.45));hr=M@v3(-.03,0,-.04);hl=M@v3(-.03,.05,-.06)
    elif w=='mort' and aim:hr,hl=v3(.42,-.12,.68),v3(.40,.14,.74)
    elif w in('case','med') and aim:hr,hl=v3(.46,-.13,.42),v3(.46,.13,.4)
    if not dead:
        if hr:P.hand('R',hr,at(-.35,-.55,-.05))
        if hl:P.hand('L',hl,at(-.05,.6,-.1))
    if w in('case','med') and not dead:M=Matrix.Translation(P.J('R Finger1') if not aim else v3(.12,-.42,.41))
    if w=='pistol' and not aim:M=None
    if dead and w!='mort':M=B@Matrix.Translation((.05,-.62,.1))@Matrix.Rotation(-1.3,4,'Y')
    body=P.netz();S=lambda f,Q:xf(f,Q)
    def waf():gun(w,Matrix.Scale(1.16 if w not in('case','med') else 1,4))
    if M and w!='mort':S(waf,M)
    if w=='mort' and aim:
        S(lambda:(cyl(0,0,0,.075,.95,'z','gun',14),cyl(0,0,.5,.09,.06,'z','team',14),cyl(0,0,-.03,.19,.05,'z','steel',14)),Matrix.Translation((.62,0,.05))@Matrix.Rotation(.42,4,'Y'));[rod(v3(.92,0,.62),v3(1.19,s*.22,.02),.022,'steel') for s in(-1,1)]
    # Gepäck und Teamfarbe
    ve='veG' if g else 'veA'
    def ruck():
        if kind=='rifle':box(-.24,0,.1,.15,.30,.34,ve,.04);box(-.322,0,.16,.02,.24,.22,'team',.01);roll(-.24,0,.47,.32,.055,'canv')
        elif kind=='rocket':box(-.23,0,.08,.13,.28,.30,ve,.04);box(-.30,0,.12,.02,.24,.2,'team',.01);[cyl(-.25,s*.09,.02,.045,.5,'z','team' if s>0 else ve,12) for s in(-1,1)]
        elif kind=='grena':
            box(-.23,0,.06,.13,.28,.32,ve,.04);box(-.30,0,.1,.02,.25,.24,'team',.01)
            if not aim:S(lambda:(cyl(0,0,-.5,.065,1.0,'z','gun',14),cyl(0,0,-.55,.13,.05,'z','steel',12)),Matrix.Translation((-.35,0,.3))@Matrix.Rotation(.6,4,'X'))
        elif kind=='eng':box(-.23,0,.06,.16,.32,.38,'orn',.04);box(-.32,0,.12,.02,.22,.2,'team',.01);cyl(-.24,.1,.44,.01,.34,'z','gun',6)
        elif kind=='medic':box(-.24,0,.08,.16,.32,.36,'wht',.04);box(-.325,0,.225,.012,.22,.065,'red',0);box(-.325,0,.145,.012,.065,.22,'red',0)
        elif kind=='flame':[(cyl(-.25,s*.1,.02,.085,.44,'z','team' if s>0 else 'red',16),ball(-.25,s*.1,.46,.085,'steel',seg=12)) for s in(-1,1)];tube([(-.25,0,.04),(-.1,-.3,-.05),(.2,-.25,.1)],.02,'rub')
        elif kind=='cyborg':box(-.23,0,.08,.15,.3,.36,'gun',.04);box(-.31,0,.14,.02,.22,.2,'team',.01);[cyl(-.3,s*.09,.36,.035,.16,'z','rust',8) for s in(-1,1)];ball(.19,0,.24,.045,'hot',seg=10)
        elif kind=='hero':box(-.2,0,.1,.1,.24,.26,ve,.03);box(-.255,0,.13,.02,.2,.18,'team',.01)
    S(ruck,B)
    if kind not in('spy','eng'):   # Schulterstücke in Teamfarbe
        for q,s in(('L',1),('R',-1)):
            a,b=P.J(q+' UpperArm'),P.J(q+' Forearm');d=(b-a).normalized();S(lambda:cyl(0,0,.03,.082,.12,'z','team',14,r2=.072,bev=.01),Matrix.Translation(a+v3(0,s*.012,.0))@d.to_track_quat('Z','Y').to_matrix().to_4x4())
    if kind=='spy':   # breite Armbinden in Teamfarbe an beiden Oberarmen
        for q in('L','R'):
            a,b=P.J(q+' UpperArm'),P.J(q+' Forearm');d=(b-a).normalized();S(lambda:cyl(0,0,.03,.112,.27,'z','binde',16,r2=.1,bev=.012),Matrix.Translation(a)@d.to_track_quat('Z','Y').to_matrix().to_4x4())
    h,n=P.J('Head'),P.J('Neck');up=(h-n).normalized();H=Matrix.Translation(h+up*.0)@Matrix.Rotation(math.atan2(up.x,up.z)*.5,4,'Y')
    def kopf():
        if kind=='spy':cyl(.02,0,.19,.19,.018,'z','coat',20);cyl(.01,0,.2,.115,.1,'z','coat',18,r2=.1);cyl(.01,0,.203,.121,.075,'z','binde',18)
        elif kind=='cyborg':box(.13,0,.09,.04,.17,.035,'hot',.01)
        elif kind=='medic':
            for q in(0,1):box(.02,0,.275,(.13,.04)[q],(.04,.13)[q],.012,'red',0)
        elif kind=='flame':cyl(.13,0,.0,.04,.06,'x','gun',12)
    S(kopf,H);return body
def mach(kind):
    def bau(T,B):
        H=kit.CUR;sets=[];name=kind if kind in F else kind+('1' if G() else '0');P=Puppe(name);big={'cyborg':1.14,'hero':1.05}.get(kind,1);nur=os.environ.get('KK_POSE')
        for p in range(NA):
            if nur and str(p) not in nur:sets.append([]);continue
            A=[];kit.group(A);b=figur(P,name,kind,p);A2=kit.fuse(A)+[b]
            for o in A2:
                if p==8:o.data.transform(Matrix.Translation((.85,0,.14))@Matrix.Rotation(-math.pi/2,4,'Y'))
                o.data.transform(Matrix.Scale(big,4))
            sets.append(A2);H.extend(A2)
        bpy.data.objects.remove(P.me);bpy.data.objects.remove(P.arm)
        def anim(p,n):
            for i,A in enumerate(sets):
                for o in A:o.visible_camera=i==p;o.hide_render=i!=p
        return dict(na=NA,anim=anim,s=SC)
    return bau
for k in W:V[k]=mach(k)
