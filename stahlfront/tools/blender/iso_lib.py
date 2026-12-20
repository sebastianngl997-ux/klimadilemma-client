# Gemeinsame Bausteine für Iso-Renderings (Gebäude, Objekte): Kamera wie im Spiel (45° gedreht, 30° Höhe, 2:1-Rauten),
# Licht von vorn links, Schattenfänger am Boden. Koordinaten in Spielfeldern: gx nach Osten, gy nach Süden, z nach oben.
import bpy,bmesh,math,json,os
from mathutils import Vector
R=2            # Überabtastung: 1 Feldkante = 40*R Pixel
RES=640
MATS={}
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True);MATS.clear()
    sc=bpy.context.scene;sc.render.engine='CYCLES';sc.cycles.samples=72;sc.cycles.use_denoising=False
    sc.render.film_transparent=True;sc.render.image_settings.color_mode='RGBA';sc.view_settings.view_transform='Standard'
    sc.render.resolution_x=sc.render.resolution_y=RES
    cam=bpy.data.cameras.new('c');cam.type='ORTHO';cam.ortho_scale=RES/(40*R);co=bpy.data.objects.new('c',cam);sc.collection.objects.link(co);sc.camera=co
    co.rotation_euler=(math.radians(60),0,math.radians(45));look=Vector((-1,1,0)).normalized()*math.cos(math.radians(30))+Vector((0,0,-math.sin(math.radians(30))))
    co.location=Vector((0,0,0))-look*40;cam.shift_y=.18   # Fußpunkt unterhalb der Bildmitte, damit hohe Gebäude Platz haben
    sun=bpy.data.lights.new('s','SUN');sun.energy=3.6;sun.angle=.06;so=bpy.data.objects.new('s',sun);sc.collection.objects.link(so)
    so.rotation_euler=Vector((.34,.5,-.82)).to_track_quat('-Z','Y').to_euler()
    w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;bg=w.node_tree.nodes['Background'];bg.inputs[1].default_value=.75;bg.inputs[0].default_value=(.62,.68,.8,1)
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
def M(k):
    D={'conc':((.42,.41,.38),.9,0,.32,7,0,.75),'conc2':((.3,.3,.29),.9,0,.32,7,0,1.0),'metal':((.2,.21,.22),.55,.8,.3,9,0,0),'steel':((.44,.45,.46),.5,.7,.3,9,0,0),
       'team':((.13,.22,.42),.55,.35,.25,8,0,0),'glass':((.2,.45,.55),.2,0,.1,4,.5,0),'warn':((.52,.4,.14),.75,.1,.35,9,0,0),'dark':((.06,.06,.065),.7,.3,.2,9,0,0),
       'rust':((.36,.2,.11),.9,.3,.4,12,0,0),'plaster':((.72,.66,.56),.95,0,.3,5,0,0),'brick':((.45,.24,.17),.95,0,.3,9,0,9),'rooftile':((.5,.2,.13),.9,0,.35,10,0,12),
       'wood':((.3,.2,.12),.9,0,.4,10,0,0),'stone':((.5,.47,.42),.95,0,.35,6,0,5),'soot':((.08,.07,.065),.95,0,.3,8,0,0),'red':((.8,.1,.08),.5,0,.1,5,.6,0),'green':((.2,.9,.3),.4,0,.1,5,1.5,0),
       'sand':((.62,.52,.36),.95,0,.3,10,0,0),'olive':((.27,.3,.2),.7,.3,.25,9,0,4),'white':((.68,.67,.63),.7,0,.25,6,0,0),'plasma':((.6,.3,.95),.2,0,.1,4,2.2,0),'fire':((1,.45,.08),.3,0,.1,4,2.5,0)}[k]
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
def render(name,outdir,meta):
    """Rendert, schneidet auf den Inhalt zu und merkt sich den Fußpunkt (Feldmitte der Grundfläche) im Bild"""
    sc=bpy.context.scene;tmp=os.path.join(outdir,'_'+name+'.png');sc.render.filepath=tmp;bpy.ops.render.render(write_still=True)
    from PIL import Image
    im=Image.open(tmp).convert('RGBA');bb=im.split()[3].point(lambda v:255 if v>10 else 0).getbbox();ax,ay=RES/2,RES/2+.18*RES   # Fußpunkt: Bildmitte, um shift_y nach unten versetzt
    im=im.crop(bb);im.save(os.path.join(outdir,name+'.png'));os.remove(tmp)
    meta[name]={'w':im.width,'h':im.height,'ax':round(ax-bb[0],1),'ay':round(ay-bb[1],1)};print('OK',name,meta[name])
