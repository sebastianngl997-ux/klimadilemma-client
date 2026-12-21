# 3D-Fahrzeugmodell (GLB/OBJ) -> Richtungs-Sprites für die Schrägansicht.
# Gleiche Kamera und gleiches Licht wie die Gebäude (iso_lib). Wanne und Turm werden getrennt gerendert,
# damit sich der Turm im Spiel unabhängig drehen kann. Beide Blätter haben denselben Bezugspunkt (Turmdrehpunkt am Boden).
# Aufruf:
#   blender -b -P veh_render.py -- <modell> <ausgabeordner> <name> [n=32] [turm=zmin,xmin,xmax] [front=+x|-x|+y|-y|auto|auto-] [roof=.8 Teamfarbe nur oberhalb roof*Höhe] [team=.35] [bw=.06 halbe Rohrbreite] [air=1 ohne Bodenschatten] [paint=1 Wüstentarnung für weiße Modelle] [tex=bild.png für OBJ ohne Material] [sink=.15 Wasserlinie] [noshadow=1] [walk=.37 na=4 Laufphasen]
# turm: Ecken oberhalb zmin (relativ, 0=Boden 1=Dach) und x zwischen xmin..xmax (relativ zur Länge, -0.5..0.5) gehören zum Turm.
import sys,os,math,json,bpy,bmesh
sys.path.insert(0,os.path.dirname(__file__))
import iso_lib
from iso_lib import reset
from mathutils import Vector,Matrix
from bpy_extras.object_utils import world_to_camera_view

a=sys.argv[sys.argv.index('--')+1:];src,out,name=a[0],a[1],a[2];opt=dict(x.split('=',1) for x in a[3:])
N=int(opt.get('n',32));BR=float(opt.get('hell','1.0'));front=opt.get('front','+x');team=float(opt.get('team','.85'));BW=float(opt.get('bw','.06'))
tur=[float(v) for v in opt['turm'].split(',')] if 'turm' in opt else None
iso_lib.RES=int(opt.get('res','240'))
os.makedirs(out,exist_ok=True)

def load():
    sc=reset()
    if opt.get('air') or opt.get('sink') or opt.get('noshadow'):
        for g in [x for x in sc.objects if x.type=='MESH' and x.is_shadow_catcher]:bpy.data.objects.remove(g)   # Flieger: Schatten zeichnet das Spiel am Boden
    bg=sc.world.node_tree.nodes['Background'];bg.inputs[0].default_value=(.66,.64,.6,1);bg.inputs[1].default_value=.55   # neutrales Umgebungslicht: kein Blaustich
    if src.lower().endswith('.obj'):bpy.ops.wm.obj_import(filepath=src)
    elif src.lower().endswith('.fbx'):bpy.ops.import_scene.fbx(filepath=src)
    else:bpy.ops.import_scene.gltf(filepath=src)
    ms=[o for o in sc.objects if o.type=='MESH' and not o.is_shadow_catcher]
    for o in ms:o.select_set(True)
    bpy.context.view_layer.objects.active=ms[0]
    bpy.ops.object.convert(target='MESH')   # Skelett/Modifikatoren anwenden: sichtbare Form statt Ruhepose-Rohdaten
    ms=[o for o in sc.objects if o.type=='MESH' and not o.is_shadow_catcher]
    for o in sc.objects:o.select_set(o in ms)
    bpy.context.view_layer.objects.active=ms[0]
    if len(ms)>1:bpy.ops.object.join()
    o=bpy.context.object;mw=o.matrix_world.copy();o.parent=None;o.matrix_world=mw   # Elterndrehung (Sketchfab: Y-oben) behalten
    bpy.ops.object.transform_apply(location=True,rotation=True,scale=True)
    # Front nach +x drehen
    if front.startswith('auto'):   # Längsachse = längere Grundrissachse; auto- dreht um 180°
        import numpy as _n;V0=_n.array([v.co[:] for v in o.data.vertices]);q=_n.percentile(V0,[1,99],axis=0);ex,ey=q[1][0]-q[0][0],q[1][1]-q[0][1]
        fr=('+x' if ex>=ey else '+y');fr=fr if not front.endswith('-') else {'+x':'-x','+y':'-y'}[fr]
    else:fr=front
    r={'+x':0,'-x':math.pi,'+y':-math.pi/2,'-y':math.pi/2}[fr]
    o.data.transform(Matrix.Rotation(r,4,'Z'))
    # lose Punkte/Kanten löschen (blähen sonst die Größe auf), Größe robust über Perzentile der Flächenpunkte
    b=bmesh.new();b.from_mesh(o.data);lv=[v for v in b.verts if not v.link_faces]
    if lv:bmesh.ops.delete(b,geom=lv,context='VERTS')
    b.to_mesh(o.data);b.free()
    import numpy as _np
    V=_np.array([v.co[:] for v in o.data.vertices]);lo=_np.percentile(V,.3,axis=0);hi=_np.percentile(V,99.7,axis=0);zlo=V[:,2].min()
    mn=Vector((lo[0],lo[1],zlo));mx=Vector((hi[0],hi[1],V[:,2].max()))
    L=mx.x-mn.x;s=1.0/L      # Länge = 1 Feld
    print("DIM",round(L,3),round(mx.y-mn.y,3),round(mx.z-mn.z,3),[m.type for m in o.modifiers])
    o.data.transform(Matrix.Translation(Vector((-(mn.x+mx.x)/2,-(mn.y+mx.y)/2,-mn.z))));o.data.transform(Matrix.Scale(s,4))
    return o,(mx.z-mn.z)*s

def split(o,H):
    """Turm als eigenes Objekt abtrennen; Drehpunkt = Mitte der Turmecken (x,y), Modell so verschieben, dass er auf (0,0) liegt"""
    if not tur:return o,None,(0,0)
    zmin,xmin,xmax=tur;bm=bmesh.new();bm.from_mesh(o.data)
    sel=[f for f in bm.faces if all(v.co.z>zmin*H and xmin<=v.co.x<=xmax or v.co.z>zmin*H and v.co.x>xmax and abs(v.co.y)<BW for v in f.verts)]
    for f in bm.faces:f.select=False
    for f in sel:f.select=True
    pts=[v.co for f in sel for v in f.verts if xmin<=v.co.x<=xmax];px=(min(p.x for p in pts)+max(p.x for p in pts))/2;py=(min(p.y for p in pts)+max(p.y for p in pts))/2
    bm.to_mesh(o.data);bm.free()
    bpy.context.view_layer.objects.active=o;bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.separate(type='SELECTED');bpy.ops.object.mode_set(mode='OBJECT')
    t=[x for x in bpy.context.selected_objects if x!=o and x.type=='MESH'][0]
    for x in(o,t):x.data.transform(Matrix.Translation(Vector((-px,-py,0))))
    return o,t,(px,py)

def teamify(o,f):
    """Grundfarbe an die Gebäude angleichen (abdunkeln) und Oberseiten leicht blau mischen: das Spiel färbt blaue Töne in die Teamfarbe um"""
    if not o:return
    for m in o.data.materials:
        if not m or not m.use_nodes:continue
        nt=m.node_tree;bs=next((n for n in nt.nodes if n.type=='BSDF_PRINCIPLED'),None)
        if not bs:continue
        for l in list(bs.inputs['Metallic'].links):nt.links.remove(l)
        bs.inputs['Metallic'].default_value=.08   # KI-Modelle melden oft Metall: spiegelt sonst den Himmel blau
        bs.inputs['Specular IOR Level'].default_value=.18
        for l in list(bs.inputs['Roughness'].links):nt.links.remove(l)
        bs.inputs['Roughness'].default_value=.78
        inp=bs.inputs['Base Color'];src_l=inp.links[0].from_socket if inp.links else None
        geo=nt.nodes.new('ShaderNodeNewGeometry');sep=nt.nodes.new('ShaderNodeSeparateXYZ');nt.links.new(geo.outputs['Normal'],sep.inputs[0])
        rmp=nt.nodes.new('ShaderNodeMapRange');rmp.inputs[1].default_value=.7;rmp.inputs[2].default_value=.85;rmp.inputs[3].default_value=0;rmp.inputs[4].default_value=f;nt.links.new(sep.outputs[2],rmp.inputs[0])
        mix=nt.nodes.new('ShaderNodeMixRGB');mix.blend_type='MIX'
        if ROOF:   # Teamfarbe nur auf den obersten Dachflächen (wie die Remap-Flächen bei TS), nicht auf dem ganzen Fahrzeug
            pos=nt.nodes.new('ShaderNodeNewGeometry');sp=nt.nodes.new('ShaderNodeSeparateXYZ');nt.links.new(pos.outputs['Position'],sp.inputs[0])
            rz=nt.nodes.new('ShaderNodeMapRange');rz.inputs[1].default_value=ROOF*HH-.004;rz.inputs[2].default_value=ROOF*HH+.004;rz.inputs[3].default_value=0;rz.inputs[4].default_value=1;nt.links.new(sp.outputs[2],rz.inputs[0])
            ml=nt.nodes.new('ShaderNodeMath');ml.operation='MULTIPLY';nt.links.new(rmp.outputs[0],ml.inputs[0]);nt.links.new(rz.outputs[0],ml.inputs[1]);nt.links.new(ml.outputs[0],mix.inputs[0])
        else:nt.links.new(rmp.outputs[0],mix.inputs[0])
        if src_l:nt.links.new(src_l,mix.inputs[1])
        else:mix.inputs[1].default_value=inp.default_value
        mix.inputs[2].default_value=(.12,.2,.62,1)
        dk=nt.nodes.new('ShaderNodeMixRGB');dk.blend_type='MULTIPLY';dk.inputs[0].default_value=1;dk.inputs[2].default_value=(BR,BR,BR*.96,1);nt.links.new(mix.outputs[0],dk.inputs[1]);nt.links.new(dk.outputs[0],inp)

def project(objs,png):
    """Altes Draufsicht-Bild (Gemini) von oben auf das Modell projizieren: Fotodetail und Markierungen statt Plastikoberfläche"""
    from PIL import Image as _I
    im=_I.open(png);W,Hh=im.size;b=im.split()[3].point(lambda v:255 if v>8 else 0).getbbox()
    img=bpy.data.images.load(png)
    m=bpy.data.materials.new('proj');m.use_nodes=True;nt=m.node_tree;bs=nt.nodes['Principled BSDF']
    t=nt.nodes.new('ShaderNodeTexImage');t.image=img;t.interpolation='Cubic';t.extension='EXTEND'
    uvn=nt.nodes.new('ShaderNodeUVMap');uvn.uv_map='proj';nt.links.new(uvn.outputs[0],t.inputs[0])
    # Seitenflächen etwas dunkler (Projektion zieht dort Streifen)
    geo=nt.nodes.new('ShaderNodeNewGeometry');sep=nt.nodes.new('ShaderNodeSeparateXYZ');nt.links.new(geo.outputs['Normal'],sep.inputs[0])
    mr=nt.nodes.new('ShaderNodeMapRange');mr.inputs[1].default_value=.2;mr.inputs[2].default_value=.8;mr.inputs[3].default_value=.62;mr.inputs[4].default_value=1;nt.links.new(sep.outputs[2],mr.inputs[0])
    hs=nt.nodes.new('ShaderNodeHueSaturation');nt.links.new(t.outputs['Color'],hs.inputs['Color'])
    ms=nt.nodes.new('ShaderNodeMapRange');ms.inputs[1].default_value=.55;ms.inputs[2].default_value=.85;ms.inputs[3].default_value=0;ms.inputs[4].default_value=1;nt.links.new(sep.outputs[2],ms.inputs[0]);nt.links.new(ms.outputs[0],hs.inputs['Saturation'])   # Seiten grau: keine Teamfarben-Streifen
    mu=nt.nodes.new('ShaderNodeMixRGB');mu.blend_type='MULTIPLY';mu.inputs[0].default_value=1;nt.links.new(hs.outputs['Color'],mu.inputs[1])
    cmb=nt.nodes.new('ShaderNodeCombineXYZ');[nt.links.new(mr.outputs[0],cmb.inputs[i]) for i in range(3)];nt.links.new(cmb.outputs[0],mu.inputs[2])
    nt.links.new(mu.outputs[0],bs.inputs['Base Color']);bs.inputs['Roughness'].default_value=.82;bs.inputs['Specular IOR Level'].default_value=.15
    for o in objs:
        me=o.data;V=[v.co for v in me.vertices];x0=min(v.x for v in V);x1=max(v.x for v in V);y0=min(v.y for v in V);y1=max(v.y for v in V)
        uv=me.uv_layers.get('proj') or me.uv_layers.new(name='proj');me.uv_layers.active=uv
        for lp in me.loops:
            c=me.vertices[lp.vertex_index].co
            px=b[0]+(c.x-x0)/(x1-x0)*(b[2]-b[0]);py=b[1]+(y1-c.y)/(y1-y0)*(b[3]-b[1])   # Bildzeilen nach unten = Süden = -y
            uv.data[lp.index].uv=(px/W,1-py/Hh)
        me.materials.clear();me.materials.append(m)

def frames(objs,hide,rotobj,tag):
    sc=bpy.context.scene;cam=sc.camera;R=iso_lib.RES
    for h in hide:h.hide_render=True
    for o in objs:o.hide_render=False
    ims=[]
    for k in range(N):
        a=2*math.pi*k/N      # Spielwinkel: 0 = Osten (+x), im Uhrzeigersinn (y zeigt nach Süden)
        for o in rotobj:o.rotation_mode='XYZ';o.rotation_euler=(0,0,-a)
        p=os.path.join(out,'_f.png');sc.render.filepath=p;bpy.ops.render.render(write_still=True)
        from PIL import Image
        ims.append(Image.open(p).convert('RGBA'))
    return ims

def demag(im):
    """Magenta-Reste vom Freistell-Hintergrund der KI-Generatoren (Rotoren, Raketen) zu Grau entsättigen"""
    import numpy as np
    a=np.asarray(im).astype(np.float32);r,g,b=a[...,0],a[...,1],a[...,2]
    m=(r-g>14)&(b-g>14)
    y=r*.3+g*.59+b*.11
    for c in range(3):a[...,c]=np.where(m,y,a[...,c])
    return Image.fromarray(a.clip(0,255).astype(np.uint8),'RGBA')

def paint(o):
    """Weiße Rohmodelle (ohne Farbtextur) mit Wüstentarnung bemalen: Tarnflecken × vorhandene Textur (behält dunkle Details)"""
    if not o.data.materials:
        m=bpy.data.materials.new('roh');m.use_nodes=True;m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.85,.85,.82,1);o.data.materials.append(m)
    for m in o.data.materials:
        if not m or not m.use_nodes:continue
        nt=m.node_tree;bs=next((n for n in nt.nodes if n.type=='BSDF_PRINCIPLED'),None)
        if not bs:continue
        inp=bs.inputs['Base Color'];src_l=inp.links[0].from_socket if inp.links else None
        tc=nt.nodes.new('ShaderNodeTexCoord');nz=nt.nodes.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=7;nz.inputs['Detail'].default_value=2
        nt.links.new(tc.outputs['Object'],nz.inputs['Vector'])
        cr=nt.nodes.new('ShaderNodeValToRGB');cr.color_ramp.interpolation='CONSTANT'
        cr.color_ramp.elements[0].position=0;cr.color_ramp.elements[0].color=(.50,.43,.30,1)
        cr.color_ramp.elements[1].position=.56;cr.color_ramp.elements[1].color=(.36,.31,.21,1)
        nt.links.new(nz.outputs['Fac'],cr.inputs['Fac'])
        mu=nt.nodes.new('ShaderNodeMixRGB');mu.blend_type='MULTIPLY';mu.inputs[0].default_value=1
        nt.links.new(cr.outputs['Color'],mu.inputs[1])
        if src_l:nt.links.new(src_l,mu.inputs[2])
        else:mu.inputs[2].default_value=inp.default_value
        nt.links.new(mu.outputs[0],inp)

def addtex(o,png):
    """OBJ ohne Materialdatei: Farbtextur über die UVs zuweisen"""
    m=bpy.data.materials.new('tex');m.use_nodes=True;nt=m.node_tree;bs=nt.nodes['Principled BSDF']
    t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(png);nt.links.new(t.outputs['Color'],bs.inputs['Base Color'])
    o.data.materials.clear();o.data.materials.append(m)

o,H=load();ROOF=float(opt.get('roof','0'));HH=H
if opt.get('sink'):
    # Schiffe: um sink*H absenken und alles unter der Wasserlinie abschneiden (der rote Rumpf liegt im Wasser)
    import bmesh as _bm
    o.data.transform(Matrix.Translation(Vector((0,0,-float(opt['sink'])*H))))
    b=_bm.new();b.from_mesh(o.data);g=b.verts[:]+b.edges[:]+b.faces[:]
    _bm.ops.bisect_plane(b,geom=g,plane_co=(0,0,0),plane_no=(0,0,1),clear_inner=True);b.to_mesh(o.data);b.free()
    H=H*(1-float(opt['sink']))
if opt.get('tex'):addtex(o,opt['tex'])
if opt.get('paint'):paint(o)
if opt.get('proj'):project([o],opt['proj'])
hull,turret,piv=split(o,H)
if opt.get('projt') and turret:project([turret],opt['projt'])
if opt.get('proj'):pass
elif turret:
    for i,m in enumerate(turret.data.materials):turret.data.materials[i]=m.copy()
    teamify(hull,float(opt.get('hteam','0')));teamify(turret,team)
else:teamify(hull,team*.6)
ax,ay=iso_lib.RES/2,iso_lib.RES/2+.18*iso_lib.RES
from PIL import Image
NA=int(opt.get('na','1'));hf=[]
if opt.get('walk'):
    # Kampfläufer: Beine unterhalb der Hüfte gegenläufig um die Hüftachse schwingen, NA Phasen = Bildzeilen
    import numpy as np
    hz=float(opt['walk'])*H;me=hull.data;co0=np.zeros(len(me.vertices)*3);me.vertices.foreach_get('co',co0);co0=co0.reshape(-1,3)
    for p in range(NA):
        if opt.get('gait')=='spider':
            # Spinnengang: zwei Beingruppen (über Kreuz) schwenken abwechselnd um die Hochachse und heben dabei an
            c=co0.copy();r=np.hypot(c[:,0],c[:,1]);r0=float(opt.get('r0','.2'));w=np.clip((r-r0)/.18,0,1)*np.clip((hz-c[:,2])/(.12*H),0,1)
            grp=np.sign(c[:,0]*c[:,1]+1e-9);ph=2*math.pi*p/NA;a=math.radians(16)*math.sin(ph)*grp*w
            x,y=c[:,0],c[:,1];c[:,0]=x*np.cos(a)-y*np.sin(a);c[:,1]=x*np.sin(a)+y*np.cos(a)
            c[:,2]+=.045*np.maximum(0,grp*math.cos(ph))*w
            me.vertices.foreach_set('co',c.ravel());me.update();hf+=frames([hull],[],[hull],'h');continue
        th=math.radians(24)*math.sin(2*math.pi*p/NA);c=co0.copy();leg=c[:,2]<hz;sd=np.sign(c[:,1]);a=th*sd
        x,z=c[:,0],c[:,2]-hz;nx=x*np.cos(a)+z*np.sin(a);nz=-x*np.sin(a)+z*np.cos(a)
        lift=np.where(sd*np.sin(2*math.pi*p/NA)>0,0,0)
        c[leg,0]=nx[leg];c[leg,2]=nz[leg]+hz
        me.vertices.foreach_set('co',c.ravel());me.update()
        hf+=frames([hull],[],[hull],'h')
else:hf=frames([hull],[turret] if turret else [],[hull]+([turret] if turret else []),'h')
tf=frames([turret],[hull],[turret],'t') if turret else []
# gemeinsamer Zuschnitt über alle Bilder
bb=None
def _clean(im):
    # Rauschen des Schattenfängers (vereinzelte schwache Pixel) entfernen, sonst wird der Zuschnitt riesig
    r,g,b_,a=im.split();a=a.point(lambda v:0 if v<20 else v);im.putalpha(a);return im
hf=[_clean(i) for i in hf];tf=[_clean(i) for i in tf]
from PIL import ImageFilter as _IF
for im in hf+tf:
    b=im.split()[3].point(lambda v:255 if v>8 else 0).filter(_IF.MinFilter(3)).getbbox()
    if b:b=(max(0,b[0]-2),max(0,b[1]-2),min(im.size[0],b[2]+2),min(im.size[1],b[3]+2))
    if b:bb=b if not bb else (min(bb[0],b[0]),min(bb[1],b[1]),max(bb[2],b[2]),max(bb[3],b[3]))
fw,fh=bb[2]-bb[0],bb[3]-bb[1];meta={}
for ims,key in((hf,'unit_'+name+'_v'),(tf,'unit_'+name+'_vt')):
    if not ims:continue
    na=len(ims)//N;sh=Image.new('RGBA',(fw*N,fh*na))
    for k,im in enumerate(ims):sh.paste(im.crop(bb),((k%N)*fw,(k//N)*fh))
    sh=demag(sh)
    sh.save(os.path.join(out,key+'.png'));meta[key]={'w':fw*N,'h':fh,'na':na,'n':N,'fw':fw,'ax':round(ax-bb[0],1),'ay':round(ay-bb[1],1),'piv':[round(piv[0],3),round(piv[1],3)]}
    print('OK',key,meta[key])
os.remove(os.path.join(out,'_f.png'))
mf=os.path.join(out,'meta.json');M=json.load(open(mf)) if os.path.exists(mf) else {};M.update(meta);json.dump(M,open(mf,'w'),indent=0)
