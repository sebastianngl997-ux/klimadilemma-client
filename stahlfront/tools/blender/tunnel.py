# Tunnelportal wie eine Betonröhre, die bündig aus der Felswand ragt (kein eigener Felshügel).
# Felswand und Plateau zeichnet das Spiel selbst; hier entsteht nur der Teil, der aus dem Fels herausschaut.
# Lokales System: Portalfeld-Mitte = (0,0), Öffnung zeigt nach +gy (Süden). Die Wand liegt etwa bei gy=-.15.
# Aufruf: KK_TEX=<texturordner> blender -b -P tunnel.py -- <ausgabeordner>
import sys,os,math,json,bpy
sys.path.insert(0,os.path.dirname(__file__))
from iso_lib import *
import iso_lib

def tube(zu=0):
    T=iso_lib.pbr('tube','concrete_wall_006',1.2,(.46,.44,.41),0) if iso_lib.TEX else 'conc2'
    V=mat('void',(.008,.008,.009),1,0,0,1,0,0);V.node_tree.nodes['Principled BSDF'].inputs['Specular IOR Level'].default_value=0
    W,H=1.5,.62                                       # Außenmaß der Röhre
    if zu==2:   # eingebrochen: Decke geborsten, Platten abgekippt, Schutt in der Öffnung
        box(0,.12,0,W,.62,H*.55,T,bev=.12);box(-.5,.44,0,.5,.14,H*.8,T,bev=.2);box(.55,.44,0,.4,.14,H*.6,T,bev=.15)
        box(-.15,.25,H*.45,.8,.45,.1,T,rot=18,bev=.03);box(.35,.35,H*.3,.5,.4,.09,T,rot=-25,bev=.03)
        box(0,.5,0,W-.4,.03,H*.45,V,bev=.1);rubble(0,.62,.55,n=34,m='stone',seed=11,s=.15);rubble(.1,.2,.4,n=14,m='stone',seed=12,s=.12)
    else:
        box(0,.12,0,W,.62,H,T,bev=.3)                     # Röhre, oben stark gerundet
        box(0,.44,0,W+.08,.14,H+.05,T,bev=.3)              # verstärkter Mündungsring
                 # Deckplatte (läuft in den Fels)
    if zu==2:pass
    elif zu:
        box(0,.5,0,W-.34,.04,H-.16,V,bev=.18)
        rubble(0,.66,.5,n=30,m='stone',seed=7,s=.14)    # verschüttet
    else:
        box(0,.515,0,W-.36,.03,H-.14,V,bev=.2)   # dunkle Öffnung
        box(0,.45,0,W-.4,.2,.015,V,bev=0)            # Boden innen im Schatten
    box(-.52,.53,.04,.08,.02,.08,'warn',bev=.01);box(.52,.53,.04,.08,.02,.08,'warn',bev=.01)   # Markierungen
    for s,sd in((-1,3),(1,5)):rubble(s*.78,.38,.22,n=9,m='stone',seed=sd,s=.08)   # Geröll an den Wandfugen
                # ausgefahrener Vorplatz

def build(d,zu):
    tube(zu)
    rot={'s':0,'e':90,'n':180,'w':-90}[d]
    objs=[o for o in bpy.context.scene.objects if o.type=='MESH' and not o.is_shadow_catcher]
    em=bpy.data.objects.new('piv',None);bpy.context.scene.collection.objects.link(em)
    for o in objs:o.parent=em
    em.rotation_euler=(0,0,math.radians(rot))

if __name__=='__main__':
    out=sys.argv[sys.argv.index('--')+1];os.makedirs(out,exist_ok=True);meta={}
    for d in 'senw':
        for zu in (0,1,2):
            reset();build(d,zu);render('iso_tport_'+d+['','_zu','_zu2'][zu],out,meta)
    json.dump(meta,open(os.path.join(out,'meta.json'),'w'),indent=0)
