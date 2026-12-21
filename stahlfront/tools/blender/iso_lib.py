# Gemeinsame Bausteine für Iso-Renderings (Gebäude, Objekte): Kamera wie im Spiel (45° gedreht, 30° Höhe, 2:1-Rauten),
# Licht von vorn links, Schattenfänger am Boden. Koordinaten in Spielfeldern: gx nach Osten, gy nach Süden, z nach oben.
import bpy,bmesh,math,json,os
from mathutils import Vector
R=2            # Überabtastung: 1 Feldkante = 40*R Pixel
RES=640
MATS={}
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True);MATS.clear()
    sc=bpy.context.scene;sc.render.engine='CYCLES';sc.cycles.samples=int(os.environ.get('KK_SAMPLES','96'));sc.cycles.use_denoising=False
    sc.render.film_transparent=True;sc.render.image_settings.color_mode='RGBA';sc.view_settings.view_transform='Standard'
    sc.render.resolution_x=sc.render.resolution_y=RES
    cam=bpy.data.cameras.new('c');cam.type='ORTHO';cam.ortho_scale=RES/(40*R);co=bpy.data.objects.new('c',cam);sc.collection.objects.link(co);sc.camera=co
    co.rotation_euler=(math.radians(60),0,math.radians(45));look=Vector((-1,1,0)).normalized()*math.cos(math.radians(30))+Vector((0,0,-math.sin(math.radians(30))))
    co.location=Vector((0,0,0))-look*40;cam.shift_y=.18   # Fußpunkt unterhalb der Bildmitte, damit hohe Gebäude Platz haben
    sun=bpy.data.lights.new('s','SUN');sun.energy=4.2;sun.angle=.1;so=bpy.data.objects.new('s',sun);sc.collection.objects.link(so)
    so.rotation_euler=Vector((.34,.5,-.82)).to_track_quat('-Z','Y').to_euler()
    w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;bg=w.node_tree.nodes['Background'];bg.inputs[1].default_value=.9;bg.inputs[0].default_value=(.62,.68,.8,1)
    bpy.ops.mesh.primitive_plane_add(size=60);g=bpy.context.object;g.is_shadow_catcher=True
    return sc
def mat(name,col,rough=.8,metal=0,noise=.25,scale=6,emit=0,panel=0):
    if name in MATS:return MATS[name]
    m=bpy.data.materials.new(name);m.use_nodes=True;nt=m.node_tree;N=nt.nodes;L=nt.links;bs=N['Principled BSDF']
    bs.inputs['Roughness'].default_value=rough;bs.inputs['Metallic'].default_value=metal
    tc=N.new('ShaderNodeTexCoord');n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=scale;n.inputs['Detail'].default_value=8;L.new(tc.outputs['Object'],n.inputs['Vector'])
    cr=N.new('ShaderNodeValToRGB');e=cr.color_ramp.elements;e[0].position=.3;e[1].position=.75
    e[0].color=tuple(c*(1-noise) for c in col)+(1,);e[1].color=tuple(min(1,c*(1+noise*.5)) for c in col)+(1,);L.new(n.outputs['Fac'],cr.inputs[0]);out=cr.outputs['Color']
    if panel:   # Plattenfugen
        b=N.new('ShaderNodeTexBrick');b.inputs['Scale'].default_value=panel;b.inputs['Mortar Size'].default_value=.006;b.inputs['Color1'].default_value=(1,1,1,1);b.inputs['Color2'].default_value=(.9,.9,.9,1);b.inputs['Mortar'].default_value=(.62,.62,.62,1);sx=N.new('ShaderNodeSeparateXYZ');L.new(tc.outputs['Object'],sx.inputs[0]);ad=N.new('ShaderNodeMath');L.new(sx.outputs[0],ad.inputs[0]);L.new(sx.outputs[1],ad.inputs[1]);cb=N.new('ShaderNodeCombineXYZ');L.new(ad.outputs[0],cb.inputs[0]);L.new(sx.outputs[2],cb.inputs[1]);L.new(cb.outputs[0],b.inputs['Vector'])
        mx=N.new('ShaderNodeMixRGB');mx.blend_type='MULTIPLY';mx.inputs[0].default_value=1;L.new(out,mx.inputs[1]);L.new(b.outputs['Color'],mx.inputs[2]);out=mx.outputs[0]
    # Schmutz in Ritzen und helle Kanten
    geo=N.new('ShaderNodeNewGeometry');pr=N.new('ShaderNodeValToRGB');pe=pr.color_ramp.elements;pe[0].position=.44;pe[0].color=(.55,.52,.48,1);pe[1].position=.56;pe[1].color=(1.25,1.25,1.25,1);L.new(geo.outputs['Pointiness'],pr.inputs[0])
    m2=N.new('ShaderNodeMixRGB');m2.blend_type='MULTIPLY';m2.inputs[0].default_value=.8;L.new(out,m2.inputs[1]);L.new(pr.outputs['Color'],m2.inputs[2]);L.new(m2.outputs[0],bs.inputs['Base Color'])
    if emit:bs.inputs['Emission Color'].default_value=col+(1,);bs.inputs['Emission Strength'].default_value=emit
    bmp=N.new('ShaderNodeBump');bmp.inputs['Strength'].default_value=.25;bmp.inputs['Distance'].default_value=.02;L.new(n.outputs['Fac'],bmp.inputs['Height']);L.new(bmp.outputs[0],bs.inputs['Normal'])
    MATS[name]=m;return m
TEX=os.environ.get('KK_TEX','')
# Foto-Materialien (CC0, polyhaven.com, Download mit fetch_textures.py): Schlüssel -> (Textur, Kacheln pro Feld, Farbton, Metall)
PBR={'conc':('concrete_slab_wall',1.6,(1,1,1),0),'conc2':('concrete_floor_worn_001',1.4,(1,1,1),0),'stone':('concrete_wall_006',2.2,(1,1,1),0),
     'metal':('metal_plate_02',2.0,(.55,.56,.58),.6),'steel':('metal_plate',2.0,(1.25,1.25,1.25),.5),'team':('blue_metal_plate',1.8,(1,1,1),.4),
     'rust':('rusty_metal_02',2.0,(1,1,1),.3),'olive':('green_metal_rust',1.8,(1,1,1),.3),'plaster':('plastered_wall_04',1.6,(1,1,1),0),
     'brick':('red_brick_03',2.4,(1,1,1),0),'corr':('corrugated_iron_02',2.4,(1,1,1),.5),'dark':('factory_wall',2.0,(.25,.25,.27),.2),
     'warn':('painted_metal_shutter',2.0,(1.0,.8,.35),.3),'white':('container_side',1.6,(1.1,1.1,1.05),.2),'grate':('metal_grate_rusty',4.0,(1,1,1),.6)}
# Panzerlack mit Plattenfugen, fleckigem Verschleiß (saubere und dreckige Stellen) und Foto-Detail darunter
ALIAS={'conc':'armor','team':'armorT','white':'armor','metal':'armor2'}
DAMAGE=float(os.environ.get('KK_DMG','0'))
ARMOR={'armor':((.5,.43,.3),'rusty_metal_02',3.2),'armor2':((.32,.3,.26),'rusty_metal_02',3.2),'armorT':((.16,.26,.48),'rusty_metal_02',2.8),'hazard':((.75,.58,.12),'rusty_metal_02',0)}
def armormat(name,col,dirt,seams):
    m=bpy.data.materials.new(name);m.use_nodes=True;N=m.node_tree.nodes;L=m.node_tree.links;bs=N['Principled BSDF'];bs.inputs['Metallic'].default_value=.35
    tc=N.new('ShaderNodeTexCoord');mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(2.5,2.5,2.5);L.new(tc.outputs['Object'],mp.inputs[0])
    def img(t,kind,col=False):
        f=os.path.join(TEX,f'{t}_{kind}.jpg')
        if not TEX or not os.path.exists(f):return None
        n=N.new('ShaderNodeTexImage');n.image=bpy.data.images.load(f,check_existing=True);n.projection='BOX';n.projection_blend=.3
        if not col:n.image.colorspace_settings.name='Non-Color'
        L.new(mp.outputs[0],n.inputs[0]);return n
    paint=N.new('ShaderNodeRGB');paint.outputs[0].default_value=col+(1,);base=paint.outputs[0]
    if name=='hazard':   # schräge Warnstreifen
        w=N.new('ShaderNodeTexWave');w.wave_type='BANDS';w.bands_direction='DIAGONAL';w.inputs['Scale'].default_value=3;w.inputs['Distortion'].default_value=0;L.new(tc.outputs['Object'],w.inputs['Vector'])
        r=N.new('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=.49;e[0].color=(.05,.045,.04,1);e[1].position=.51;e[1].color=col+(1,);r.color_ramp.interpolation='CONSTANT';L.new(w.outputs['Color'],r.inputs[0]);base=r.outputs['Color']
    d=img(dirt,'diff',True);nr=img(dirt,'nor');ro=img(dirt,'rough')
    # Fleckmaske: großflächiges Rauschen, scharf geschnitten -> saubere Lackflächen und abgeplatzte/rostige Stellen
    n1=N.new('ShaderNodeTexNoise');n1.inputs['Scale'].default_value=3.5;n1.inputs['Detail'].default_value=10;n1.inputs['Roughness'].default_value=.65;L.new(tc.outputs['Object'],n1.inputs['Vector'])
    geo=N.new('ShaderNodeNewGeometry')
    bl=N.new('ShaderNodeMapRange');bl.inputs['From Min'].default_value=.52;bl.inputs['From Max'].default_value=.64;L.new(n1.outputs['Fac'],bl.inputs[0])      # Flecken (~30 %)
    ed=N.new('ShaderNodeMapRange');ed.inputs['From Min'].default_value=.53;ed.inputs['From Max'].default_value=.6;L.new(geo.outputs['Pointiness'],ed.inputs[0])  # Kantenabrieb
    mxm=N.new('ShaderNodeMath');mxm.operation='MAXIMUM';L.new(bl.outputs[0],mxm.inputs[0]);L.new(ed.outputs[0],mxm.inputs[1])
    mk=N.new('ShaderNodeValToRGB');L.new(mxm.outputs[0],mk.inputs[0])
    col_out=base
    if d:
        hs=N.new('ShaderNodeHueSaturation');hs.inputs['Saturation'].default_value=.35;hs.inputs['Value'].default_value=.5;L.new(d.outputs['Color'],hs.inputs['Color'])
        mx=N.new('ShaderNodeMixRGB');L.new(mk.outputs['Color'],mx.inputs[0]);L.new(base,mx.inputs[1]);L.new(hs.outputs['Color'],mx.inputs[2]);col_out=mx.outputs[0]
        # Lack nimmt leicht das Foto-Detail an (Kratzer, Flecken)
        ov=N.new('ShaderNodeMixRGB');ov.blend_type='OVERLAY';ov.inputs[0].default_value=.32;L.new(col_out,ov.inputs[1]);L.new(d.outputs['Color'],ov.inputs[2]);col_out=ov.outputs[0]
    # großflächige Schmutzwolken (Staub, Rußfahnen)
    n2=N.new('ShaderNodeTexNoise');n2.inputs['Scale'].default_value=1.1;n2.inputs['Detail'].default_value=6;L.new(tc.outputs['Object'],n2.inputs['Vector'])
    r2=N.new('ShaderNodeValToRGB');e=r2.color_ramp.elements;e[0].position=.35;e[0].color=(.55,.5,.44,1);e[1].position=.7;e[1].color=(1,1,1,1);L.new(n2.outputs['Fac'],r2.inputs[0])
    m2=N.new('ShaderNodeMixRGB');m2.blend_type='MULTIPLY';m2.inputs[0].default_value=1;L.new(col_out,m2.inputs[1]);L.new(r2.outputs['Color'],m2.inputs[2]);col_out=m2.outputs[0]
    # senkrechte Laufspuren (Regen, Ruß): Rauschen stark in z gestreckt
    mp2=N.new('ShaderNodeMapping');mp2.inputs['Scale'].default_value=(14,14,.7);L.new(tc.outputs['Object'],mp2.inputs[0])
    n4=N.new('ShaderNodeTexNoise');n4.inputs['Scale'].default_value=1;n4.inputs['Detail'].default_value=4;L.new(mp2.outputs[0],n4.inputs['Vector'])
    r4=N.new('ShaderNodeValToRGB');e=r4.color_ramp.elements;e[0].position=.5;e[0].color=(1,1,1,1);e[1].position=.72;e[1].color=(.55,.5,.45,1);L.new(n4.outputs['Fac'],r4.inputs[0])
    m5=N.new('ShaderNodeMixRGB');m5.blend_type='MULTIPLY';m5.inputs[0].default_value=.6;L.new(col_out,m5.inputs[1]);L.new(r4.outputs['Color'],m5.inputs[2]);col_out=m5.outputs[0]
    if seams:   # Plattenfugen
        br=N.new('ShaderNodeTexBrick');br.inputs['Scale'].default_value=seams;br.inputs['Mortar Size'].default_value=.012;br.inputs['Brick Width'].default_value=1.4;br.inputs['Row Height'].default_value=.6;br.inputs['Bias'].default_value=0
        br.inputs['Color1'].default_value=(1.04,1.03,1.0,1);br.inputs['Color2'].default_value=(.78,.76,.72,1);br.inputs['Bias'].default_value=0;br.inputs['Mortar'].default_value=(.22,.2,.18,1)
        sx=N.new('ShaderNodeSeparateXYZ');L.new(tc.outputs['Object'],sx.inputs[0]);a2=N.new('ShaderNodeMath');L.new(sx.outputs[0],a2.inputs[0]);L.new(sx.outputs[1],a2.inputs[1]);cb=N.new('ShaderNodeCombineXYZ');L.new(a2.outputs[0],cb.inputs[0]);L.new(sx.outputs[2],cb.inputs[1]);L.new(cb.outputs[0],br.inputs['Vector'])
        m3=N.new('ShaderNodeMixRGB');m3.blend_type='MULTIPLY';m3.inputs[0].default_value=1;L.new(col_out,m3.inputs[1]);L.new(br.outputs['Color'],m3.inputs[2]);col_out=m3.outputs[0]
        bp=N.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.6;bp.inputs['Distance'].default_value=.01;L.new(br.outputs['Fac'],bp.inputs['Height'])
        if nr:nm=N.new('ShaderNodeNormalMap');L.new(nr.outputs['Color'],nm.inputs['Color']);L.new(nm.outputs[0],bp.inputs['Normal'])
        L.new(bp.outputs[0],bs.inputs['Normal'])
    if DAMAGE>0:
        n3=N.new('ShaderNodeTexNoise');n3.inputs['Scale'].default_value=1.6;n3.inputs['Detail'].default_value=9;n3.inputs['Roughness'].default_value=.7;L.new(tc.outputs['Object'],n3.inputs['Vector'])
        r3=N.new('ShaderNodeValToRGB');e=r3.color_ramp.elements;e[0].position=.62-DAMAGE*.12;e[0].color=(1,1,1,1);e[1].position=.7-DAMAGE*.12;e[1].color=(.04,.035,.03,1);L.new(n3.outputs['Fac'],r3.inputs[0])
        m4=N.new('ShaderNodeMixRGB');m4.blend_type='MULTIPLY';m4.inputs[0].default_value=1;L.new(col_out,m4.inputs[1]);L.new(r3.outputs['Color'],m4.inputs[2]);col_out=m4.outputs[0]
    L.new(col_out,bs.inputs['Base Color'])
    rr=N.new('ShaderNodeMapRange');rr.inputs['To Min'].default_value=.45;rr.inputs['To Max'].default_value=.95;L.new(mk.outputs['Color'],rr.inputs[0]);L.new(rr.outputs[0],bs.inputs['Roughness'])
    return m
def pbr(name,tex,sc,tint,metal):
    m=bpy.data.materials.new(name);m.use_nodes=True;nt=m.node_tree;N=nt.nodes;L=nt.links;bs=N['Principled BSDF'];bs.inputs['Metallic'].default_value=metal
    tc=N.new('ShaderNodeTexCoord');mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(sc,sc,sc);L.new(tc.outputs['Object'],mp.inputs[0])
    def img(kind,col=False):
        f=os.path.join(TEX,f'{tex}_{kind}.jpg')
        if not os.path.exists(f):return None
        n=N.new('ShaderNodeTexImage');n.image=bpy.data.images.load(f,check_existing=True);n.projection='BOX';n.projection_blend=.25
        if not col:n.image.colorspace_settings.name='Non-Color'
        L.new(mp.outputs[0],n.inputs[0]);return n
    d=img('diff',True);ao=img('ao');r=img('rough');nr=img('nor')
    col=d.outputs['Color'] if d else None
    if col is not None:
        t=N.new('ShaderNodeMixRGB');t.blend_type='MULTIPLY';t.inputs[0].default_value=1;t.inputs[2].default_value=tint+(1,);L.new(col,t.inputs[1]);col=t.outputs[0]
        if ao:a2=N.new('ShaderNodeMixRGB');a2.blend_type='MULTIPLY';a2.inputs[0].default_value=.8;L.new(col,a2.inputs[1]);L.new(ao.outputs['Color'],a2.inputs[2]);col=a2.outputs[0]
        # Kantenabrieb (helle Kanten) und Schmutz in Vertiefungen
        geo=N.new('ShaderNodeNewGeometry');pr=N.new('ShaderNodeValToRGB');e=pr.color_ramp.elements;e[0].position=.45;e[0].color=(.6,.58,.55,1);e[1].position=.55;e[1].color=(1.15,1.13,1.1,1);L.new(geo.outputs['Pointiness'],pr.inputs[0])
        w=N.new('ShaderNodeMixRGB');w.blend_type='MULTIPLY';w.inputs[0].default_value=.7;L.new(col,w.inputs[1]);L.new(pr.outputs['Color'],w.inputs[2]);col=w.outputs[0]
        # Schmutz von unten (Spritzwasser/Staub)
        sep=N.new('ShaderNodeSeparateXYZ');L.new(tc.outputs['Object'],sep.inputs[0]);gr=N.new('ShaderNodeMapRange');gr.inputs['From Min'].default_value=0;gr.inputs['From Max'].default_value=.35;gr.inputs['To Min'].default_value=.55;gr.inputs['To Max'].default_value=1;L.new(sep.outputs[2],gr.inputs[0])
        dz=N.new('ShaderNodeMixRGB');dz.blend_type='MULTIPLY';dz.inputs[0].default_value=1;L.new(col,dz.inputs[1]);L.new(gr.outputs[0],dz.inputs[2]);col=dz.outputs[0]
        L.new(col,bs.inputs['Base Color'])
    if name in('conc2',) and col is not None:
        ns=N.new('ShaderNodeTexNoise');ns.inputs['Scale'].default_value=2.5;ns.inputs['Detail'].default_value=10;L.new(tc.outputs['Object'],ns.inputs['Vector'])
        rs=N.new('ShaderNodeValToRGB');e=rs.color_ramp.elements;e[0].position=.42;e[0].color=(.45,.42,.38,1);e[1].position=.6;e[1].color=(1.05,1.03,1,1);L.new(ns.outputs['Fac'],rs.inputs[0])
        ms=N.new('ShaderNodeMixRGB');ms.blend_type='MULTIPLY';ms.inputs[0].default_value=1;L.new(col,ms.inputs[1]);L.new(rs.outputs['Color'],ms.inputs[2]);L.new(ms.outputs[0],bs.inputs['Base Color'])
    if r:L.new(r.outputs['Color'],bs.inputs['Roughness'])
    if nr:nm=N.new('ShaderNodeNormalMap');nm.inputs['Strength'].default_value=1.2;L.new(nr.outputs['Color'],nm.inputs['Color']);L.new(nm.outputs[0],bs.inputs['Normal'])
    return m
def M(k):
    if k in MATS:return MATS[k]
    if k in ALIAS:k2=ALIAS[k];MATS[k]=M(k2);return MATS[k]
    if k in ARMOR:MATS[k]=armormat(k,*ARMOR[k]);return MATS[k]
    if TEX and k in PBR and os.path.exists(os.path.join(TEX,PBR[k][0]+'_diff.jpg')):MATS[k]=pbr(k,*PBR[k]);return MATS[k]
    D={'conc':((.42,.41,.38),.9,0,.32,7,0,.75),'conc2':((.3,.3,.29),.9,0,.32,7,0,1.0),'metal':((.2,.21,.22),.55,.8,.3,9,0,0),'steel':((.44,.45,.46),.5,.7,.3,9,0,0),
       'team':((.13,.22,.42),.55,.35,.25,8,0,0),'glass':((.12,.2,.24),.15,0,.1,4,.08,0),'warn':((.52,.4,.14),.75,.1,.35,9,0,0),'dark':((.06,.06,.065),.7,.3,.2,9,0,0),
       'rust':((.36,.2,.11),.9,.3,.4,12,0,0),'plaster':((.72,.66,.56),.95,0,.3,5,0,0),'brick':((.45,.24,.17),.95,0,.3,9,0,9),'rooftile':((.5,.2,.13),.9,0,.35,10,0,12),
       'wood':((.3,.2,.12),.9,0,.4,10,0,0),'stone':((.5,.47,.42),.95,0,.35,6,0,5),'soot':((.08,.07,.065),.95,0,.3,8,0,0),'red':((.8,.1,.08),.5,0,.1,5,.6,0),'green':((.2,.9,.3),.4,0,.1,5,1.5,0),
       'sand':((.6,.5,.34),.95,0,.35,10,0,0),'drift':((.34,.28,.19),1,0,.35,6,0,0),'olive':((.27,.3,.2),.7,.3,.25,9,0,4),'white':((.68,.67,.63),.7,0,.25,6,0,0),'plasma':((.6,.3,.95),.2,0,.1,4,2.2,0),'fire':((1,.45,.08),.3,0,.1,4,2.5,0),'corr':((.4,.4,.38),.6,.5,.3,9,0,0)}[k]
    return mat(k,*D)
def _fin(o,m,bev):
    o.data.materials.append(M(m) if isinstance(m,str) else m)
    if bev:b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=2
    for p in o.data.polygons:p.use_smooth=False
    return o
def box(gx,gy,z,sx,sy,sz,m='conc',rot=0,bev=.025):
    """Quader: Mittelpunkt gx,gy (Felder), Unterkante z, Ausdehnung sx (O-W), sy (N-S), sz (Höhe)"""
    bpy.ops.mesh.primitive_cube_add(size=1,location=(gx,-gy,z+sz/2));o=bpy.context.object;o.scale=(sx,sy,sz);o.rotation_euler=(0,0,-math.radians(rot));return _fin(o,m,bev)
def cyl(gx,gy,z,r,h,m='metal',axis='z',seg=20,bev=.02,r2=None):
    bpy.ops.mesh.primitive_cone_add(vertices=seg,radius1=r,radius2=r if r2 is None else r2,depth=h,location=(gx,-gy,z+h/2));o=bpy.context.object
    if axis=='x':o.rotation_euler=(0,math.radians(90),0);o.location=(gx,-gy,z)
    if axis=='y':o.rotation_euler=(math.radians(90),0,0);o.location=(gx,-gy,z)
    o=_fin(o,m,bev)
    for p in o.data.polygons:p.use_smooth=len(p.vertices)==4
    return o
def dome(gx,gy,z,r,m='steel',sz=1):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=24,ring_count=12,radius=r,location=(gx,-gy,z));o=bpy.context.object;o.scale=(1,1,sz)
    bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.co.z<-.001],context='VERTS');bm.to_mesh(o.data);bm.free();o=_fin(o,m,0)
    for p in o.data.polygons:p.use_smooth=True
    return o
def gable(gx,gy,z,sx,sy,h,m='rooftile',along='x',over=.06):
    """Satteldach über Grundfläche sx*sy, First entlang 'x' (O-W) oder 'y' (N-S)"""
    a,b=sx/2+over,sy/2+over
    if along=='x':v=[(-a,-b,0),(a,-b,0),(a,b,0),(-a,b,0),(-a,0,h),(a,0,h)];f=[(0,1,5,4),(2,3,4,5),(1,2,5),(3,0,4),(0,3,2,1)]
    else:v=[(-a,-b,0),(a,-b,0),(a,b,0),(-a,b,0),(0,-b,h),(0,b,h)];f=[(1,2,5,4),(3,0,4,5),(0,1,4),(2,3,5),(0,3,2,1)]
    me=bpy.data.meshes.new('g');me.from_pydata(v,[],f);o=bpy.data.objects.new('g',me);bpy.context.scene.collection.objects.link(o);o.location=(gx,-gy,z);return _fin(o,m,.012)
def pyramid(gx,gy,z,s,h,m='rooftile'):
    a=s/2;me=bpy.data.meshes.new('p');me.from_pydata([(-a,-a,0),(a,-a,0),(a,a,0),(-a,a,0),(0,0,h)],[],[(0,1,4),(1,2,4),(2,3,4),(3,0,4),(0,3,2,1)]);o=bpy.data.objects.new('p',me);bpy.context.scene.collection.objects.link(o);o.location=(gx,-gy,z);return _fin(o,m,.01)
def pipe(pts,r=.04,m='metal'):
    """Rohr durch Punkte (gx,gy,z)"""
    cu=bpy.data.curves.new('c','CURVE');cu.dimensions='3D';sp=cu.splines.new('POLY');sp.points.add(len(pts)-1)
    for p,(x,y,z) in zip(sp.points,pts):p.co=(x,-y,z,1)
    cu.bevel_depth=r;cu.bevel_resolution=3;o=bpy.data.objects.new('c',cu);bpy.context.scene.collection.objects.link(o);o.data.materials.append(M(m));return o
def rubble(gx,gy,r,n=14,m='stone',seed=1,s=.09):
    """Schutthaufen aus unregelmäßigen Brocken (verformte Kugeln, keine Würfel), zur Mitte hin aufgehäuft"""
    import random;from mathutils import noise as _n;rn=random.Random(seed)
    for i in range(n):
        a=rn.random()*6.28;d=r*rn.random()**.6;q=s*(.5+rn.random())*(1.3-d/max(r,.01)*.6)
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=q,location=(gx+math.cos(a)*d,-(gy+math.sin(a)*d),q*.25))
        o=bpy.context.object;sd=rn.random()*50
        for v in o.data.vertices:v.co*=1+_n.noise(v.co*9+Vector((sd,sd,sd)))*.35
        o.scale=(1.3,1,.6);o.rotation_euler=(rn.random()*.6,rn.random()*.6,rn.random()*3);o.data.materials.append(M(m))
# ---------------- Detailbibliothek: macht aus Kisten glaubwürdige Industriebauten ----------------
import random as _R
def railing(x0,y0,x1,y1,z,h=.11,m='steel'):
    L=math.hypot(x1-x0,y1-y0);n=max(2,int(L/.18))
    for i in range(n+1):u=i/n;cyl(x0+(x1-x0)*u,y0+(y1-y0)*u,z,.008,h,m,seg=6,bev=0)
    pipe([(x0,y0,z+h),(x1,y1,z+h)],.009,m);pipe([(x0,y0,z+h*.5),(x1,y1,z+h*.5)],.006,m)
def ladder(x,y,z0,z1,face='s',m='steel'):
    dx,dy={'s':(0,.012),'e':(.012,0)}[face]
    for s_ in (-.035,.035):pipe([(x+(s_ if face=='s' else 0)+dx,y+(s_ if face=='e' else 0)+dy,z0),(x+(s_ if face=='s' else 0)+dx,y+(s_ if face=='e' else 0)+dy,z1)],.006,m)
    k=z0
    while k<z1:pipe([(x-(.035 if face=='s' else 0)+dx,y-(.035 if face=='e' else 0)+dy,k),(x+(.035 if face=='s' else 0)+dx,y+(.035 if face=='e' else 0)+dy,k)],.004,m);k+=.05
def vent(x,y,z,s=.12):box(x,y,z,s,s*.8,s*.45,'metal',bev=.008);box(x,y,z+s*.45,s*.92,s*.72,.01,'grate',bev=0)
def acunit(x,y,z):box(x,y,z,.16,.12,.09,'white',bev=.01);cyl(x,y,z+.09,.045,.012,'grate',seg=16,bev=0);box(x+.06,y,z,.03,.12,.05,'metal',bev=0)
def lamp(x,y,z,c='glass'):box(x,y,z,.025,.025,.012,'metal',bev=0);box(x,y,z-.012,.02,.02,.008,c,bev=0)
def pipes(pts,n=3,r=.018,m='steel',off=.04):
    for i in range(n):pipe([(p[0]+i*off*.7,p[1]+i*off*.7,p[2]) for p in pts],r,m)
def door(x,y,face,w=.14,h=.22,m='metal'):
    if face=='s':box(x,y+.004,0,w+.04,.02,h+.03,'steel',bev=.004);box(x,y+.012,0,w,.02,h,m,bev=0);lamp(x,y+.03,h+.07)
    else:box(x+.004,y,0,.02,w+.04,h+.03,'steel',bev=.004);box(x+.012,y,0,.02,w,h,m,bev=0);lamp(x+.03,y,h+.07)
def winstrip(cx,cy,z,L,face,n,h=.06,w=.09):
    for i in range(n):
        f=(i+.5)/n-.5
        if face=='s':box(cx+f*L,cy+.006,z,w+.02,.012,h+.02,'steel',bev=0);box(cx+f*L,cy+.012,z+.01,w,.012,h,'glass',bev=0)
        else:box(cx+.006,cy+f*L,z,.012,w+.02,h+.02,'steel',bev=0);box(cx+.012,cy+f*L,z+.01,.012,w,h,'glass',bev=0)
def block(cx,cy,z,sx,sy,h,m='conc',seed=0,roof=True,par=.05,wins=1,mat_roof='conc2'):
    """Gebäudekörper mit Sockel, Wandfeldern, Brüstung, Fensterbändern und Dachaufbauten (sichtbare Seiten: Süd und Ost)"""
    rn=_R.Random(seed);box(cx,cy,z,sx+.03,sy+.03,.04,'conc2',bev=.006)
    box(cx,cy,z+.04,sx,sy,h-.04,m,bev=.012)
    # Wandfelder: flache Lisenen an Süd- und Ostseite
    for i in range(1,max(2,int(sx/.32))):box(cx-sx/2+i*sx/max(2,int(sx/.32)),cy+sy/2+.008,z+.04,.035,.016,h-.06,m,bev=.004)
    for i in range(1,max(2,int(sy/.32))):box(cx+sx/2+.008,cy-sy/2+i*sy/max(2,int(sy/.32)),z+.04,.016,.035,h-.06,m,bev=.004)
    if wins:
        for zz in [z+h*.55] if h<.6 else [z+h*.3,z+h*.66]:
            winstrip(cx,cy+sy/2,zz,sx*.8,'s',max(2,int(sx/.16)));winstrip(cx+sx/2,cy,zz,sy*.8,'e',max(2,int(sy/.16)))
    if roof:
        box(cx,cy,z+h,sx,sy,.012,mat_roof,bev=0)
        for (ax,ay,bx,by) in ((cx-sx/2,cy-sy/2,cx+sx/2,cy-sy/2),(cx-sx/2,cy+sy/2,cx+sx/2,cy+sy/2)):box((ax+bx)/2,ay,z+h,sx+.02,.035,par,m,bev=.006)
        for (ax,ay,bx,by) in ((cx-sx/2,cy-sy/2,cx-sx/2,cy+sy/2),(cx+sx/2,cy-sy/2,cx+sx/2,cy+sy/2)):box(ax,(ay+by)/2,z+h,.035,sy+.02,par,m,bev=.006)
        for k in range(int(sx*sy*6)+1):
            x=cx+(rn.random()-.5)*sx*.7;y=cy+(rn.random()-.5)*sy*.7
            (vent if rn.random()<.55 else acunit)(x,y,z+h+.012)
    return z+h
# ---------------- Panzerbau-Bauteile (Schrägen, Luken, Scharten, Lamellen, Streben) ----------------
def prism(cx,cy,z,sx,sy,h,ins=(.1,.1,.1,.1),m='armor',bev=.012):
    """Körper mit schrägen Seiten: ins=(West,Ost,Nord,Süd) = wie weit die Oberkante nach innen rückt"""
    w,e,n,s_=ins;x0,x1,y0,y1=-sx/2,sx/2,-sy/2,sy/2
    v=[(x0,y0,0),(x1,y0,0),(x1,y1,0),(x0,y1,0),(x0+w,y0+n,h),(x1-e,y0+n,h),(x1-e,y1-s_,h),(x0+w,y1-s_,h)]
    v=[(a,-b,c) for a,b,c in v];f=[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]
    me=bpy.data.meshes.new('p');me.from_pydata(v,[],f);o=bpy.data.objects.new('p',me);bpy.context.scene.collection.objects.link(o);o.location=(cx,-cy,z);return _fin(o,m,bev)
def slits(cx,cy,z,L,face,n=3,w=.07,h=.018):
    for i in range(n):
        f=(i+.5)/n-.5
        if face=='s':box(cx+f*L,cy+.004,z,w,.02,h,'dark',bev=0)
        else:box(cx+.004,cy+f*L,z,.02,w,h,'dark',bev=0)
def hatch(cx,cy,z,face,w=.14,h=.16):
    if face=='s':box(cx,cy+.006,z,w+.03,.016,h+.03,'armor2',bev=.004);box(cx,cy+.012,z+.015,w,.012,h,'metal',bev=.003);box(cx+w*.35,cy+.02,z+h*.5,.02,.01,.02,'steel',bev=0)
    else:box(cx+.006,cy,z,.016,w+.03,h+.03,'armor2',bev=.004);box(cx+.012,cy,z+.015,.012,w,h,'metal',bev=.003);box(cx+.02,cy+w*.35,z+h*.5,.01,.02,.02,'steel',bev=0)
def louver(cx,cy,z,face,w=.18,h=.12,n=5):
    for i in range(n):
        zz=z+h*i/n
        o=box(cx,cy+.01,zz,w,.01,h/n*.8,'metal',bev=0) if face=='s' else box(cx+.01,cy,zz,.01,w,h/n*.8,'metal',bev=0)
        o.rotation_euler=(.6,0,0) if face=='s' else (0,-.6,0)
    if face=='s':box(cx,cy,z-.01,w+.03,.03,h+.02,'armor2',bev=.004)
    else:box(cx,cy,z-.01,.03,w+.03,h+.02,'armor2',bev=.004)
def buttress(cx,cy,face,h=.4,L=.22,w=.07,m='armor'):
    """Strebepfeiler: Keil, der von der Wand schräg zum Boden läuft"""
    if face=='s':v=[(-w/2,0,0),(w/2,0,0),(w/2,L,0),(-w/2,L,0),(-w/2,0,h),(w/2,0,h)]
    else:v=[(0,-w/2,0),(0,w/2,0),(L,w/2,0),(L,-w/2,0),(0,-w/2,h),(0,w/2,h)]
    v=[(a,-b,c) for a,b,c in v];f=[(0,1,2,3),(0,4,5,1),(1,5,2),(0,3,4),(3,2,5,4)]
    me=bpy.data.meshes.new('b');me.from_pydata(v,[],f);o=bpy.data.objects.new('b',me);bpy.context.scene.collection.objects.link(o);o.location=(cx,-cy,0);return _fin(o,m,.006)
def wreck(sx,sy,seed=5):
    """Schadensgeometrie: Trümmer am Fuß, herausgerissene Platten, verbogene Träger"""
    rn=_R.Random(seed);rubble(sx*.35,sy*.45,.25,10+int(DAMAGE*12),'armor2',seed,.07);rubble(-sx*.3,sy*.4,.2,8,'conc',seed+1,.06)
    for k in range(int(2+DAMAGE*4)):
        o=box((rn.random()-.5)*sx*.9,sy*.45+rn.random()*.2,.02,.14+rn.random()*.1,.1,.012,'armor',rot=rn.random()*90,bev=0);o.rotation_euler=(rn.random()*.6,rn.random()*.6,rn.random()*3)
    for k in range(int(DAMAGE*3)):
        pipe([((rn.random()-.5)*sx*.6,(rn.random()-.5)*sy*.6,.5),((rn.random()-.5)*sx*.8,(rn.random()-.5)*sy*.8,.1)],.01,'soot')
def imperfect(seed=1):
    """Macht alles unperfekt: Bodenplatten ausgefranst und fleckig, Körper leicht verbeult, Sandverwehungen, Flicken, Krempel"""
    rn=_R.Random(seed);objs=[o for o in bpy.context.scene.objects if o.type=='MESH' and not o.is_shadow_catcher]
    if not objs:return
    xs=[];ys=[]
    for o in objs:
        for c in o.bound_box:
            w=o.matrix_world@Vector(c);xs.append(w.x);ys.append(-w.y)
    x0,x1,y0,y1=min(xs),max(xs),min(ys),max(ys)
    for o in objs:
        d=o.dimensions
        if d.z<.09 and d.x>1.2 and o.location.z<.05:      # Bodenplatte: Ränder ausfransen, Ecken abbrechen
            for md in list(o.modifiers):
                if md.type=='DISPLACE':o.modifiers.remove(md)
            sub=o.modifiers.new('u','SUBSURF');sub.subdivision_type='SIMPLE';sub.levels=sub.render_levels=4
            tx=bpy.data.textures.new('e','CLOUDS');tx.noise_scale=.35;tx.noise_depth=3;dm=o.modifiers.new('e','DISPLACE');dm.texture=tx;dm.strength=.09;dm.direction='X';dm.texture_coords='GLOBAL'
            tx2=bpy.data.textures.new('e2','CLOUDS');tx2.noise_scale=.3;dm2=o.modifiers.new('e2','DISPLACE');dm2.texture=tx2;dm2.strength=.09;dm2.direction='Y';dm2.texture_coords='GLOBAL'
        elif d.z>.15:                                       # Körper leicht verbeulen
            tx=bpy.data.textures.new('b','CLOUDS');tx.noise_scale=.4;dm=o.modifiers.new('b','DISPLACE');dm.texture=tx;dm.strength=.018;dm.texture_coords='GLOBAL'
            if not any(md.type=='SUBSURF' for md in o.modifiers):sub=o.modifiers.new('u','SUBSURF');sub.subdivision_type='SIMPLE';sub.levels=sub.render_levels=2;o.modifiers.move(len(o.modifiers)-1,0)
    # Ölflecken und Schmutz auf dem Boden
    for k in range(rn.randint(4,8)):
        r=rn.uniform(.06,.2);bpy.ops.mesh.primitive_circle_add(vertices=14,radius=r,fill_type='NGON',location=(rn.uniform(x0,x1),-rn.uniform(y0,y1),.066));o=bpy.context.object;o.scale=(1,rn.uniform(.5,1),1)
        for v in o.data.vertices:v.co*=rn.uniform(.6,1.3)
        o.data.materials.append(M('soot'))
    # Sandverwehungen an den Wandfüßen (Süd- und Ostseite) und Geröll an den Plattenrändern
    for k in range(rn.randint(5,9)):
        side=rn.random()<.5;x=rn.uniform(x0,x1) if side else x1-rn.uniform(0,.5);y=y1-rn.uniform(0,.5) if side else rn.uniform(y0,y1)
        bpy.ops.mesh.primitive_uv_sphere_add(segments=12,ring_count=6,radius=rn.uniform(.07,.16),location=(x,-y,.03));o=bpy.context.object;o.scale=(rn.uniform(1,2),rn.uniform(.6,1),rn.uniform(.1,.2));o.rotation_euler=(0,0,rn.random()*3);o.data.materials.append(M('drift'))
    for k in range(rn.randint(8,14)):
        t=rn.random();e=rn.randrange(4);x=(x0+(x1-x0)*t) if e<2 else (x0 if e==2 else x1);y=(y0+(y1-y0)*t) if e>=2 else (y0 if e==0 else y1)
        q=rn.uniform(.025,.06);bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1,radius=q,location=(x,-y,q*.3));o=bpy.context.object;o.scale=(1.4,1,.6);o.data.materials.append(M('conc2'))
    # Krempel: Fassgruppen, Kisten, angelehnte Ersatzplatte, Kabel
    for k in range(rn.randint(1,3)):
        cx,cy=rn.uniform(x0+.1,x1-.1),y1-rn.uniform(.05,.25)
        for j in range(rn.randint(2,4)):
            m=rn.choice(['rust','olive','armor2']);cyl(cx+j*.07*rn.uniform(.8,1.2),cy+rn.uniform(-.04,.04),.06,.032,.09,m,seg=12,bev=.004);cyl(cx+j*.07,cy,.1,.034,.008,'metal',seg=12,bev=0)
    for k in range(rn.randint(1,2)):
        o=box(x1-rn.uniform(.05,.25),rn.uniform(y0+.2,y1-.2),.06,.16,.12,.1,rn.choice(['olive','wood','armor2']),rot=rn.uniform(-25,25),bev=.006)
    o=box(rn.uniform(x0+.3,x1-.3),y1-.06,.06,.3,.02,.22,'armor',bev=.004);o.rotation_euler=(-.35,0,rn.uniform(-.2,.2))
    pipe([(x0+.2,y1-.1,.065),(x0+.6,y1-.05,.065),(x0+.9,y1-.18,.065)],.008,'dark')
def render(name,outdir,meta):
    """Rendert, schneidet auf den Inhalt zu und merkt sich den Fußpunkt (Feldmitte der Grundfläche) im Bild"""
    sc=bpy.context.scene;tmp=os.path.join(outdir,'_'+name+'.png');sc.render.filepath=tmp;bpy.ops.render.render(write_still=True)
    from PIL import Image
    im=Image.open(tmp).convert('RGBA');bb=im.split()[3].point(lambda v:255 if v>10 else 0).getbbox();ax,ay=RES/2,RES/2+.18*RES   # Fußpunkt: Bildmitte, um shift_y nach unten versetzt
    im=im.crop(bb);im.save(os.path.join(outdir,name+'.png'));os.remove(tmp)
    meta[name]={'w':im.width,'h':im.height,'ax':round(ax-bb[0],1),'ay':round(ay-bb[1],1)};print('OK',name,meta[name])
