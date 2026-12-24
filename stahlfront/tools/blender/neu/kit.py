# Modellbaukasten der neuen Grafik: alle Formen entstehen hier per Code (keine fremden Modelle).
# Koordinaten: x = vorn, y = links, z = oben. 1 Einheit = 1 Feldkante.
import bpy,bmesh,math,random,os
from mathutils import Vector,Matrix
MATS={};CUR=[];STYLE='A'
def group(L):
    global CUR
    CUR=L;return L
def style(s):
    global STYLE
    STYLE=s
# ---------------------------------------------------------------- Materialien
def _n(nt,t,**k):
    n=nt.nodes.new(t)
    for a,b in k.items():setattr(n,a,b)
    return n
TEX=os.environ.get('KK_TEX','/tmp/claude-0/s/390339142346/scratchpad/tex')
def paint(name,col,rough=.55,metal=.0,wear=.5,dust=.5,var=.12,edge=(.5,.48,.44),dustc=(.3,.25,.18),grime=.85,stripes=None,emit=None,es=0,seam=0,camo=None,run=0,oil=None,chip=None,fleck=None,fuge=(.52,.51,.49)):
    """Lack wie bei echtem Gerät: Tarnflecken, Bleche mit feinen Fugen, Abplatzer und Kratzer (Foto-Masken), Öl, Laufspuren, Staub"""
    m=bpy.data.materials.new(name);m.use_nodes=True;nt=m.node_tree;L=nt.links;b=nt.nodes['Principled BSDF']
    b.inputs['Roughness'].default_value=rough;b.inputs['Metallic'].default_value=metal
    if emit:
        b.inputs['Base Color'].default_value=(*col,1);b.inputs['Emission Color'].default_value=(*emit,1);b.inputs['Emission Strength'].default_value=es;return m
    geo=_n(nt,'ShaderNodeNewGeometry');tc=_n(nt,'ShaderNodeTexCoord');P=tc.outputs['Object'];oil=(.5 if seam else .25) if oil is None else oil
    def noise(s,d=5,r=.55,scl=None,rot=None):
        n=_n(nt,'ShaderNodeTexNoise');n.inputs['Scale'].default_value=s;n.inputs['Detail'].default_value=d;n.inputs['Roughness'].default_value=r;v=P
        if scl:mp=_n(nt,'ShaderNodeMapping');mp.inputs['Scale'].default_value=scl;mp.inputs['Rotation'].default_value=rot or (0,0,0);L.new(P,mp.inputs[0]);v=mp.outputs[0]
        L.new(v,n.inputs['Vector']);return n.outputs['Fac']
    def rng(v,a,b_,c=0,d=1):
        n=_n(nt,'ShaderNodeMapRange');n.inputs[1].default_value=a;n.inputs[2].default_value=b_;n.inputs[3].default_value=c;n.inputs[4].default_value=d;L.new(v,n.inputs[0]);return n.outputs[0]
    def mix(f,a,c,mode='MIX'):
        n=_n(nt,'ShaderNodeMixRGB',blend_type=mode)
        for i,v in((0,f),(1,a),(2,c)):
            if isinstance(v,(int,float)):n.inputs[i].default_value=v if i==0 else (v,v,v,1)
            elif isinstance(v,tuple):n.inputs[i].default_value=(*v,1)
            else:L.new(v,n.inputs[i])
        return n.outputs[0]
    def mul(a,c,op='MULTIPLY'):
        n=_n(nt,'ShaderNodeMath',operation=op)
        for i,v in((0,a),(1,c)):
            if isinstance(v,(int,float)):n.inputs[i].default_value=v
            else:L.new(v,n.inputs[i])
        return n.outputs[0]
    def photo(f,s,off=0):
        p=os.path.join(TEX,f+'.jpg')
        if not os.path.exists(p):return noise(18*s,8,.7)
        im=bpy.data.images.load(p,check_existing=True);im.colorspace_settings.name='Non-Color';t=_n(nt,'ShaderNodeTexImage',projection='BOX',projection_blend=.15);t.image=im
        mp=_n(nt,'ShaderNodeMapping');mp.inputs['Scale'].default_value=(s,s,s);mp.inputs['Location'].default_value=(off,off*.7,off*.4);L.new(P,mp.inputs[0]);L.new(mp.outputs[0],t.inputs[0]);bw=_n(nt,'ShaderNodeRGBToBW');L.new(t.outputs[0],bw.inputs[0]);return bw.outputs[0]
    base=(*col,)
    if stripes:
        w=_n(nt,'ShaderNodeTexWave',wave_type='BANDS',bands_direction='DIAGONAL');w.inputs['Scale'].default_value=stripes[1];L.new(P,w.inputs['Vector'])
        r=_n(nt,'ShaderNodeValToRGB');r.color_ramp.interpolation='CONSTANT';e=r.color_ramp.elements;e[0].color=(*col,1);e[1].position=.5;e[1].color=(*stripes[0],1);L.new(w.outputs['Color'],r.inputs[0]);base=r.outputs[0]
    c=mix(rng(noise(3.2),.35,.65),tuple(x*(1-var) for x in col) if not stripes else base,tuple(min(1,x*(1+var)) for x in col) if not stripes else base)
    for i,q in enumerate(camo or ()):   # Tarnmuster: scharf begrenzte, gestreckte Flecken je Farbton
        fl=noise(q[1],2.2,.42,(1,1.7,1.5),(.3+i,.2,.5+i*1.3));c=mix(rng(fl,q[2],q[2]+.012),c,q[0])
    bfac=None
    if seam:   # Bleche: feine Fugen, kaum sichtbarer Helligkeitsversatz je Platte
        so=_n(nt,'ShaderNodeSeparateXYZ');L.new(P,so.inputs[0]);sn=_n(nt,'ShaderNodeSeparateXYZ');L.new(tc.outputs['Normal'],sn.inputs[0])
        ab=lambda o:mul(o,0,'ABSOLUTE')
        def br(a,b_,k0):
            cb=_n(nt,'ShaderNodeCombineXYZ');L.new(a,cb.inputs[0]);L.new(b_,cb.inputs[1]);k=_n(nt,'ShaderNodeTexBrick');k.offset=.31;k.offset_frequency=3;k.squash=.55;k.squash_frequency=2
            for i,v in(('Scale',1),('Mortar Size',.0021),('Mortar Smooth',.25),('Bias',0),('Brick Width',.31*seam*k0),('Row Height',.172*seam)):k.inputs[i].default_value=v
            k.inputs['Color1'].default_value=(.93,.93,.93,1);k.inputs['Color2'].default_value=(1.05,1.05,1.05,1);k.inputs['Mortar'].default_value=(*fuge,1);L.new(cb.outputs[0],k.inputs['Vector'])
            v=_n(nt,'ShaderNodeTexVoronoi');v.inputs['Randomness'].default_value=0;v.inputs['Scale'].default_value=1/.0344/seam;L.new(cb.outputs[0],v.inputs['Vector']);return k.outputs['Color'],k.outputs['Fac'],rng(v.outputs['Distance'],.1,.17)
        T=br(so.outputs[0],so.outputs[1],1);Q=br(so.outputs[0],so.outputs[2],.8);F=br(so.outputs[1],so.outputs[2],.9);mz=rng(ab(sn.outputs[2]),.55,.6);my=rng(ab(sn.outputs[0]),.68,.72)
        pc=mix(mz,mix(my,Q[0],F[0]),T[0]);bfac=mix(mz,mix(my,Q[1],F[1]),T[1]);c=mix(.85,c,pc,'MULTIPLY')
        rv=mix(mz,mix(my,Q[2],F[2]),T[2]);c=mix(mul(rng(noise(5,2),.54,.58),.55),c,mix(1,c,mix(rv,(.5,.49,.47),(1,1,1)),'MULTIPLY'))
    dirt=photo('metal_plate_02_rough',1.15);fein=photo('concrete_floor_worn_001_rough',2.3,.3)
    # Ausbleichen und Flecken aus der Fotomaske
    c=mix(fleck if fleck is not None else .75 if seam else .5,c,mix(rng(dirt,.2,.95),(.62,.6,.57),(1.16,1.15,1.12)),'MULTIPLY')
    # senkrechte Laufspuren
    sr=noise(1,4,.6,(46,46,2.6));c=mix(mul(mul(rng(sr,.54,.68),rng(noise(3.4,3),.42,.6)),.5 if seam else .3),c,tuple(x*.38 for x in col))
    if run:
        c=mix(mul(mul(rng(noise(1,5,.6,(30,30,2.2),(0,0,.4)),.52,.66),rng(noise(3,4),.47,.6)),run),c,(.17,.075,.035))
    # Abplatzer: Grundierung/blankes Metall, vor allem an Kanten
    bv=_n(nt,'ShaderNodeBevel',samples=4);bv.inputs['Radius'].default_value=.012
    d=_n(nt,'ShaderNodeVectorMath',operation='DOT_PRODUCT');L.new(bv.outputs[0],d.inputs[0]);L.new(geo.outputs['Normal'],d.inputs[1]);kn=rng(d.outputs['Value'],.985,.88)
    ed=mul(kn,rng(noise(26,8,.7),.42,.58,.05,1));c=mix(mul(ed,wear),c,edge)
    if wear>.2:
        cp=chip or tuple(x*.4+.02 for x in col);c=mix(mul(mul(rng(noise(30,9,.75),.645,.67),rng(noise(4,3),.45,.6)),wear*.9),c,cp)
        # Kratzer: hauchdünn, in zwei Richtungen
        for q,(r_,t_) in enumerate(((.7,.665),(-.45,.675))):c=mix(mul(rng(noise(1,2,.5,(9,150,60),(0,.2,r_)),t_,t_+.02),wear*.6),c,edge)
        c=mix(mul(rng(fein,.62,.8),wear*.55),c,edge)
    # Schmutz in Ecken
    ao=_n(nt,'ShaderNodeAmbientOcclusion',samples=4);ao.inputs['Distance'].default_value=.075
    c=mix(1,c,mix(rng(ao.outputs['AO'],.3,.95),(1-grime,1-grime,(1-grime)*.95),(1,1,1)),'MULTIPLY')
    # Öl: dunkle, glänzende Schmierer
    ol=None
    if oil:ol=mul(mul(rng(noise(5.5,5,.62,(1,1,.5),(.4,.1,.9)),.6,.66),rng(noise(2.1,1),.5,.6)),oil);c=mix(ol,c,(.025,.022,.018))
    # Staub von unten und auf waagerechten Flächen
    sp=_n(nt,'ShaderNodeSeparateXYZ');L.new(geo.outputs['Position'],sp.inputs[0])
    if dust:
        c=mix(mul(mul(rng(sp.outputs[2],.24,.0),rng(noise(7,6),.3,.6,.35,1)),dust),c,dustc)
        up=_n(nt,'ShaderNodeSeparateXYZ');L.new(geo.outputs['Normal'],up.inputs[0]);c=mix(mul(mul(rng(up.outputs[2],.7,1),rng(noise(4.4,7,.65),.45,.72)),dust*.5),c,dustc)
    if bfac is not None:
        bp=_n(nt,'ShaderNodeBump',invert=True);bp.inputs['Strength'].default_value=.6;bp.inputs['Distance'].default_value=.004;L.new(bfac,bp.inputs['Height']);b2=_n(nt,'ShaderNodeBump');b2.inputs['Strength'].default_value=.22;b2.inputs['Distance'].default_value=.004;L.new(dirt,b2.inputs['Height']);L.new(bp.outputs[0],b2.inputs['Normal']);L.new(b2.outputs[0],b.inputs['Normal'])
    ro=rng(dirt,.2,.9,rough+.14,rough-.12)
    if ol:ro=mix(ol,ro,.16)
    L.new(ro,b.inputs['Roughness']);L.new(c,b.inputs['Base Color'])
    if FAST and not m.get('leucht') and b.inputs['Emission Strength'].default_value==0 or FAST and max(b.inputs[('Emission' if 'Emission' in b.inputs else 'Emission Color')].default_value[:3])==0:schnell(m,b,col)
    return m
DEF={
 'A':dict(run=.35,seam=1,camo=(((.115,.1,.062),2.3,.56),((.05,.058,.045),2.9,.61)),col=(.3,.255,.17),rough=.62,wear=.62,edge=(.46,.42,.34),var=.1,dust=.6,chip=(.1,.075,.05)),
 'A2':dict(col=(.085,.082,.066),rough=.65,wear=.5,edge=(.3,.29,.25)),
 'G':dict(run=.5,seam=1.1,camo=(((.085,.03,.02),2.4,.555),((.017,.017,.018),3.1,.6)),col=(.06,.054,.049),rough=.52,metal=.25,wear=.6,edge=(.36,.32,.28),var=.12,chip=(.16,.07,.035)),
 'G2':dict(col=(.095,.036,.022),rough=.68,wear=.5,edge=(.32,.2,.14)),
 'N':dict(run=.8,seam=.9,camo=(((.15,.165,.175),1.5,.57),((.075,.085,.095),1.9,.63)),col=(.25,.262,.265),rough=.55,wear=.35,edge=(.5,.5,.5),dust=0,chip=(.2,.08,.04)),
 'N2':dict(col=(.11,.115,.118),rough=.62,wear=.3,edge=(.32,.32,.32),dust=0,run=.4),
 'team':dict(col=(.009,.042,.33),rough=.62,wear=.7,edge=(.2,.28,.5),dust=.35,var=.1,grime=.7,chip=(.05,.055,.07),oil=.35),
 'gun':dict(col=(.045,.044,.042),rough=.42,metal=.55,wear=.55,edge=(.25,.245,.235),dust=.25,oil=.5),
 'steel':dict(col=(.19,.185,.175),rough=.45,metal=.7,wear=.5,edge=(.45,.44,.42),dust=.3,oil=.5),
 'track':dict(col=(.085,.075,.065),rough=.55,metal=.5,wear=.9,edge=(.42,.39,.34),dust=.55),
 'rub':dict(col=(.03,.029,.028),rough=.85,wear=.25,edge=(.12,.11,.1),dust=.55),
 'dark':dict(col=(.018,.017,.016),rough=.8,wear=0,dust=.1),
 'glass':dict(col=(.03,.045,.05),rough=.08,metal=.4,wear=0,dust=0,grime=.3),
 'rust':dict(col=(.12,.06,.036),rough=.85,wear=.4,edge=(.24,.13,.08)),
 'cell':dict(col=(.02,.026,.034),rough=.3,metal=.3,wear=.25,edge=(.12,.13,.15),dust=.1),
 'canv':dict(col=(.2,.18,.11),rough=.95,wear=.1,edge=(.3,.27,.2)),
 'white':dict(col=(.5,.49,.46),rough=.6,wear=.4,edge=(.7,.69,.66)),
 'haz':dict(col=(.72,.42,.03),rough=.55,wear=.4,edge=(.8,.7,.5),stripes=((.03,.03,.03),5.5)),
 'yel':dict(col=(.72,.42,.03),rough=.5,wear=.45,edge=(.85,.75,.5)),
 'red':dict(col=(.5,.03,.02),rough=.5,wear=.35,edge=(.8,.5,.4)),
 'conc':dict(col=(.36,.345,.31),rough=.9,wear=.25,edge=(.55,.53,.48),dust=.4,var=.18),
 'conc2':dict(col=(.2,.19,.17),rough=.95,wear=.2,edge=(.4,.38,.34),dust=.4,var=.2),
 'crane':dict(col=(.4,.25,.06),rough=.55,wear=.55,edge=(.7,.62,.45),run=.5),
 'deck':dict(col=(.13,.13,.125),rough=.9,wear=.2,edge=(.3,.3,.29),dust=0,seam=1.2,run=.45,var=.2),
 'crG':dict(col=(.5,.23,.02),rough=.1,wear=.7,edge=(.95,.72,.3),dust=0,grime=.85,var=.5,oil=0),
 'crB':dict(col=(.02,.17,.48),rough=.1,wear=.7,edge=(.35,.78,.95),dust=0,grime=.85,var=.5,oil=0),
 'amb':dict(col=(.7,.28,.04),emit=(1,.33,.03),es=.55),
 'lit':dict(col=(.42,.27,.10),emit=(1,.66,.30),es=.22),
 'hot':dict(col=(.5,.1,.02),emit=(1,.14,.012),es=1.0),
 'grn':dict(col=(.1,.5,.1),emit=(.25,1,.12),es=.7),
}
def mat(k):
    if k=='b':k=STYLE
    elif k=='b2':k=STYLE+'2'
    if k not in MATS:MATS[k]=paint(k,**DEF[k])
    return MATS[k]
# ---------------------------------------------------------------- Grundformen
FAST=os.environ.get('FAST','1')=='1'
def schnell(m,b,col):
    """nur Kamerastrahlen werten das volle Material aus, Streulicht nimmt die Grundfarbe (rechnet viel schneller, sieht gleich aus)"""
    nt=m.node_tree;ou=next(n for n in nt.nodes if n.type=='OUTPUT_MATERIAL');lp=nt.nodes.new('ShaderNodeLightPath');di=nt.nodes.new('ShaderNodeBsdfDiffuse');di.inputs[0].default_value=(*[x*.85 for x in col[:3]],1);mx=nt.nodes.new('ShaderNodeMixShader')
    nt.links.new(lp.outputs['Is Camera Ray'],mx.inputs[0]);nt.links.new(di.outputs[0],mx.inputs[1]);nt.links.new(b.outputs[0],mx.inputs[2]);nt.links.new(mx.outputs[0],ou.inputs[0])
def glatt(me):
    """weiche Flächen mit harten Kanten ab 38 Grad (Blender 4.0 und ab 4.1)"""
    if hasattr(me,'use_auto_smooth'):me.use_auto_smooth=True;me.auto_smooth_angle=math.radians(38)
    else:me.set_sharp_from_angle(angle=math.radians(38))
def mesh(v,f,m='b',bev=.008,seg=2,smooth=False,loc=(0,0,0),rot=None):
    me=bpy.data.meshes.new('m');me.from_pydata([tuple(p) for p in v],[],f);bm=bmesh.new();bm.from_mesh(me);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(me);bm.free()
    o=bpy.data.objects.new('m',me);bpy.context.scene.collection.objects.link(o);me.materials.append(mat(m))
    if rot is not None:me.transform(rot if isinstance(rot,Matrix) else Matrix.Rotation(rot,4,'Z'))
    me.transform(Matrix.Translation(Vector(loc)))
    if bev:b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=seg;b.limit_method='ANGLE';b.angle_limit=math.radians(28)
    if smooth:
        for p in me.polygons:p.use_smooth=True
        glatt(me)
    CUR.append(o);return o
def eul(rx=0,ry=0,rz=0):return Matrix.Rotation(rz,4,'Z')@Matrix.Rotation(ry,4,'Y')@Matrix.Rotation(rx,4,'X')
def box(x,y,z,sx,sy,sz,m='b',bev=.008,rot=None):
    """z = Unterkante; rot = (rx,ry,rz) in Grad um die Mitte"""
    a,b,c=sx/2,sy/2,sz/2;v=[(i*a,j*b,k*c) for i in(-1,1) for j in(-1,1) for k in(-1,1)]
    f=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]
    return mesh(v,f,m,min(bev,min(sx,sy,sz)*.3),2,loc=(x,y,z+c),rot=eul(*[math.radians(r) for r in rot]) if rot else None)
def loft(S,m='b',bev=.01,cap=True,smooth=False,loc=(0,0,0)):
    """Rumpf aus Querschnitten entlang x: S=[(x,[(y,z),...]),...], nur rechte Hälfte (y>=0) von unten nach oben, wird gespiegelt"""
    R=[]
    for x,pts in S:
        h=[(x,y,z) for y,z in pts];R.append(h+[(x,-y,z) for x,y,z in reversed(h)])
    n=len(R[0]);v=[p for r in R for p in r];f=[]
    for i in range(len(R)-1):
        for j in range(n):f.append((i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j))
    if cap:f+=[tuple(range(n)),tuple(range((len(R)-1)*n,len(R)*n))]
    me=mesh(v,f,m,bev,2,smooth,loc)
    bm=bmesh.new();bm.from_mesh(me.data);bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-5);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(me.data);bm.free();return me
def prof(P,y0,y1,m='b',bev=.008,loc=(0,0,0)):
    """Seitenprofil (x,z) zwischen y0 und y1 ausziehen"""
    n=len(P);v=[(x,y0,z) for x,z in P]+[(x,y1,z) for x,z in P];f=[tuple(range(n)),tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]
    return mesh(v,f,m,bev,loc=loc)
def plan(P,z0,z1,m='b',top=None,bev=.01,mirror=True,loc=(0,0,0),rot=None):
    """Grundriss (x,y) nach oben ziehen; P nur y>=0 von vorn nach hinten; top = eigener oberer Umriss oder Faktor"""
    if mirror:Q=P+[(x,-y) for x,y in reversed(P) if y>1e-6]
    else:Q=P
    if top is None:T=Q
    elif isinstance(top,(int,float)):
        cx=sum(p[0] for p in Q)/len(Q);T=[(cx+(x-cx)*top,y*top) for x,y in Q]
    else:T=top+[(x,-y) for x,y in reversed(top) if y>1e-6] if mirror else top
    n=len(Q);v=[(x,y,z0) for x,y in Q]+[(x,y,z1) for x,y in T];f=[tuple(range(n)),tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]
    return mesh(v,f,m,bev,loc=loc,rot=rot)
def cyl(x,y,z,r,L,ax='z',m='gun',seg=20,r2=None,bev=.004,cx=False):
    """Zylinder ab (x,y,z) entlang ax mit Länge L (cx: mittig)"""
    r2=r if r2 is None else r2;s=-L/2 if cx else 0
    v=[(math.cos(2*math.pi*i/seg)*q,math.sin(2*math.pi*i/seg)*q,h) for q,h in((r,s),(r2,s+L)) for i in range(seg)]
    f=[tuple(range(seg)),tuple(range(seg,2*seg))]+[(i,(i+1)%seg,seg+(i+1)%seg,seg+i) for i in range(seg)]
    R={'z':Matrix.Identity(4),'x':Matrix.Rotation(math.pi/2,4,'Y'),'y':Matrix.Rotation(-math.pi/2,4,'X')}[ax] if isinstance(ax,str) else ax
    return mesh(v,f,m,bev,2,True,(x,y,z),R)
def ball(x,y,z,r,m='b',s=(1,1,1),seg=20,half=False):
    bm=bmesh.new();bmesh.ops.create_uvsphere(bm,u_segments=seg,v_segments=seg//2,radius=r)
    if half:bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=(0,0,0),plane_no=(0,0,1),clear_inner=True)
    me=bpy.data.meshes.new('s');bm.to_mesh(me);bm.free();me.transform(Matrix.Translation((x,y,z))@Matrix.Diagonal((*s,1)));me.materials.append(mat(m))
    for p in me.polygons:p.use_smooth=True
    o=bpy.data.objects.new('s',me);bpy.context.scene.collection.objects.link(o);CUR.append(o);return o
def tube(P,r=.01,m='gun',res=2,cyc=False):
    cu=bpy.data.curves.new('c','CURVE');cu.dimensions='3D';sp=cu.splines.new('POLY');sp.points.add(len(P)-1);sp.use_cyclic_u=cyc
    for p,q in zip(sp.points,P):p.co=(*q,1)
    cu.bevel_depth=r;cu.bevel_resolution=res;cu.materials.append(mat(m));o=bpy.data.objects.new('c',cu);bpy.context.scene.collection.objects.link(o);CUR.append(o);return o
def both(f,*a,**k):
    for s in(1,-1):f(s,*a,**k)
# ---------------------------------------------------------------- Bauteile
def loopP(x0,x1,h,r0,r1,z0=0):
    """Kettenverlauf: unten flach zwischen den Endrollen, vorn und hinten angehoben"""
    P=[]
    def arc(cx,cz,r,a0,a1,n=8):
        for i in range(n+1):a=a0+(a1-a0)*i/n;P.append((cx+math.cos(a)*r,cz+math.sin(a)*r))
    arc(x1-r1,h-r1,r1,math.radians(-50),math.radians(90));arc(x0+r0,h-r0,r0,math.radians(90),math.radians(230))
    P.append((x0+r0+h*.55,z0+.004));P.append((x1-r1-h*.55,z0+.004));return P
def track(y,x0,x1,w,h,n=6,r=None,rw=None,pads=None,cover=False):
    """Vollständige Kette: Glieder einzeln, Laufrollen, Antriebsrad, Leitrad"""
    r=r or h*.42;P=loopP(x0,x1,h,r,r);C=P+[P[0]];D=[0]
    for a,b in zip(C,C[1:]):D.append(D[-1]+math.dist(a,b))
    T=D[-1];pads=pads or int(T/.042);v=[];f=[]
    for i in range(pads):
        s=T*i/pads;k=next(j for j in range(len(D)-1) if D[j+1]>=s);a,b=C[k],C[k+1];t=(s-D[k])/max(1e-6,D[k+1]-D[k]);px,pz=a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t
        ang=math.atan2(b[1]-a[1],b[0]-a[0]);dx,dz=math.cos(ang),math.sin(ang);nx,nz=dz,-dx;ln=T/pads*.4
        for (q0,q1,h0,h1,ww) in((-ln,ln,-.012,.006,w/2),(-ln*.35,ln*.35,.004,.016,w*.46)):
            o=len(v)
            for sx in(q0,q1):
                for sy in(-ww,ww):
                    for hh in(h0,h1):v.append((px+dx*sx+nx*hh,y+sy,pz+dz*sx+nz*hh))
            f+=[tuple(o+q for q in t2) for t2 in((0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3))]
    mesh(v,f,'track',.0025,1)
    out=1 if y>0 else -1;rw=rw or h*.31
    prof([(x0+r*1.1,h*.92),(x1-r*1.1,h*.92),(x1-h*.95,h*.2),(x0+h*.95,h*.2)],y-w*.3,y+w*.3,'dark',0)   # innen dunkel
    for i in range(n):
        x=x0+h*.82+(x1-x0-h*1.64)*i/(n-1);cyl(x,y,rw+.012,rw,w*.9,'y','rub',20,cx=True);cyl(x,y+out*w*.46,rw+.012,rw*.72,.012,'y','b2',16,cx=True);cyl(x,y+out*w*.5,rw+.012,rw*.26,.014,'y','steel',10,cx=True)
    for x,q in((x0+r,r*.8),(x1-r,r*.8)):
        cyl(x,y,h-r,q,w*.86,'y','gun',14,cx=True);cyl(x,y+out*w*.46,h-r,q*.62,.014,'y','steel',12,cx=True)
def wheel(x,y,r,w,m2='b2',seg=26):
    out=1 if y>0 else -1;cyl(x,y,r,r*.95,w,'y','rub',seg,cx=True,bev=r*.12)
    v=[];f=[];n=18
    for i in range(n):
        a=2*math.pi*i/n;R=Matrix.Rotation(a,4,'Y');o=len(v)
        for sx in(-r*.09,r*.09):
            for sy in(-w*.5,w*.5):
                for hh in(r*.9,r*1.02):q=R@Vector((sx,sy,hh));v.append((x+q.x,y+q.y,r+q.z))
        f+=[tuple(o+q for q in t2) for t2 in((0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3))]
    mesh(v,f,'rub',0)
    cyl(x,y+out*w*.42,r,r*.62,w*.18,'y',m2,18,cx=True);cyl(x,y+out*w*.52,r,r*.24,w*.12,'y','steel',10,cx=True)
    for i in range(6):a=i*math.pi/3;cyl(x+math.cos(a)*r*.42,y+out*w*.51,r+math.sin(a)*r*.42,r*.06,w*.06,'y','steel',6,cx=True,bev=0)
def barrel(x,y,z,L,r,m='gun',brake=1,sleeve=True,el=0):
    R=Matrix.Translation((x,y,z))@Matrix.Rotation(-math.radians(el),4,'Y')@Matrix.Rotation(math.pi/2,4,'Y');n0=len(CUR)
    def c(s,r_,l,mm,seg=18):o=cyl(0,0,s,r_,l,'z',mm,seg);o.data.transform(R)
    c(0,r*1.75,L*.16,'b');c(L*.14,r*1.25,L*.34,m if not sleeve else 'b2');c(0,r,L,m)
    if sleeve:c(L*.5,r*1.45,L*.12,m)
    if brake==1:c(L*.88,r*1.6,L*.13,m);c(L*.92,r*1.72,L*.02,'dark');c(L*.965,r*1.72,L*.015,'dark')
    if brake==2:
        c(L*.86,r*1.9,L*.05,m);c(L*.95,r*1.9,L*.05,m);c(L*.9,r*1.2,L*.1,m)
    c(L*1.001,r*.62,.004,'dark')
def hatch(x,y,z,r=.055,m='b',ring=True):
    if ring:cyl(x,y,z,r*1.25,.012,'z','b2',20)
    cyl(x,y,z+.008,r,.018,'z',m,20);box(x-r*.95,y,z+.012,.014,r*.9,.016,'gun',.002);box(x+r*.3,y,z+.024,r*.7,.01,.008,'gun',.002)
def peri(x,y,z,s=.03,rz=0):box(x,y,z,s*.7,s*1.3,s*.8,'b2',.003,(0,0,rz));box(x+s*.3*math.cos(math.radians(rz)),y+s*.3*math.sin(math.radians(rz)),z+s*.15,s*.2,s*1.0,s*.45,'glass',0,(0,0,rz))
def grille(x,y,z,sx,sy,n=6,m='gun',ax='x',glow=None):
    box(x,y,z-.006,sx+.02,sy+.02,.012,'b2',.003);box(x,y,z,sx,sy,.008,glow or 'dark',0)
    for i in range(n):
        t=(i+.5)/n-.5
        if ax=='x':box(x+t*sx,y,z+.002,sx/n*.45,sy,.014,m,.002,(0,28,0))
        else:box(x,y+t*sy,z+.002,sx,sy/n*.45,.014,m,.002,(28,0,0))
def lamp(x,y,z,r=.018,m='lit',ax='x'):cyl(x-.012,y,z,r*1.35,.02,ax,'gun',12);cyl(x+.004,y,z,r,.008,ax,m,12,bev=0)
def ant(x,y,z,h=.32,lean=-.05):tube([(x,y,z),(x+lean*.3,y,z+h*.5),(x+lean,y,z+h)],.0035,'gun',1);cyl(x,y,z,.011,.03,'z','gun',8)
def smoke(x,y,z,s,n=3):
    for i in range(n):
        o=cyl(0,0,0,.014,.055,'z','gun',10);o.data.transform(Matrix.Translation((x-i*.034,y,z))@Matrix.Rotation(math.radians(-58*s),4,'X')@Matrix.Rotation(math.radians(25),4,'Y'))
def crate(x,y,z,sx=.1,sy=.08,sz=.06,m='b2'):box(x,y,z,sx,sy,sz,m,.006);box(x,y,z+sz*.62,sx*1.04,sy*1.04,.008,'gun',.002);box(x+sx*.5,y,z+sz*.35,.008,sy*.25,sz*.2,'steel',.001)
def roll(x,y,z,L,r=.028,m='canv',ax='y'):
    cyl(x,y,z+r,r,L,ax,m,12,cx=True,bev=.008)
    for t in(-.3,.3):cyl(x+(t*L if ax=='x' else 0),y+(t*L if ax=='y' else 0),z+r,r*1.08,.012,ax,'dark',12,cx=True,bev=0)
def bolts(P,z,r=.006,m='steel'):
    for x,y in P:cyl(x,y,z,r,.006,'z',m,6,bev=0)
def pod(x,y,z,nx,ny,r,L,m='b',tip='red',gap=1.25,el=0):
    """Raketenkasten: ny breit, nx hoch, Rohröffnungen nach vorn; el = Anstellwinkel"""
    W=ny*r*2*gap+r*.8;H=nx*r*2*gap+r*.8;A=[];global CUR;old=CUR;CUR=A
    box(0,0,-H/2,L,W,H,m,.01);box(-L*.3,0,-H/2-.006,.03,W+.012,H+.012,'b2',.003);box(L*.3,0,-H/2-.006,.03,W+.012,H+.012,'b2',.003)
    for i in range(nx):
        for j in range(ny):
            yy=(j-(ny-1)/2)*2*r*gap;zz=(i-(nx-1)/2)*2*r*gap;cyl(L/2-.004,yy,zz,r,.01,'x','dark',14,bev=0);cyl(L/2-.03,yy,zz,r*.8,.034,'x',tip,14,r2=r*.3,bev=0)
            cyl(-L/2-.004,yy,zz,r*.8,.006,'x','dark',12,bev=0)
    T=Matrix.Translation((x,y,z))@Matrix.Rotation(-math.radians(el),4,'Y')
    for o in A:o.data.transform(T)
    CUR=old;CUR.extend(A);return A
def xf(fn,M):
    """Bauteile von fn() anschließend mit M verschieben/drehen"""
    global CUR
    old=CUR;A=[];CUR=A;fn();CUR=old
    for o in A:
        if o.type=='CURVE':o.data.transform(M)
        else:o.data.transform(M)
    CUR.extend(A);return A

def fuse(L):
    """Modifikatoren anwenden und alles zu einem Netz verschmelzen (beschleunigt das Rendern stark)"""
    if not L:return L
    dg=bpy.context.evaluated_depsgraph_get();bm=bmesh.new();ms=[]
    for o in L:
        ev=o.evaluated_get(dg);me=bpy.data.meshes.new_from_object(ev);m=me.materials[0];
        if m not in ms:ms.append(m)
        k=ms.index(m);me.transform(o.matrix_world)
        for p in me.polygons:p.material_index=k
        bm.from_mesh(me);bpy.data.meshes.remove(me)
    me=bpy.data.meshes.new('f');bm.to_mesh(me);bm.free()
    for m in ms:me.materials.append(m)
    for p in me.polygons:p.use_smooth=me.materials[p.material_index].name!='st'
    glatt(me)
    for o in L:bpy.data.objects.remove(o)
    n=bpy.data.objects.new('f',me);bpy.context.scene.collection.objects.link(n);return [n]

def states(H,n,fn):
    """n Zustände bauen (fn(i) zeichnet Zustand i); Rückgabe: anim-Funktion, die Zustand p zeigt"""
    global CUR
    sets=[]
    for i in range(n):
        A=[];CUR=A;fn(i);A=fuse(A);sets.append(A);H.extend(A)
    CUR=H
    def anim(p,_=0):
        for i,A in enumerate(sets):
            for o in A:o.visible_camera=i==p;o.hide_render=i!=p
    return anim
