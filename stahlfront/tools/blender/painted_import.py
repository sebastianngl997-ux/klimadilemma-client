# Übernimmt von einer Bild-KI übermalte Gebäude (Magenta-Hintergrund) ins Spiel:
#   python3 painted_import.py <renderordner mit meta.json> <zielordner> name=datei [name=datei ...]
# Magenta wird freigestellt; dunkles Magenta (Schatten) wird zu halbdurchsichtigem Schatten. Das Bild wird auf die Breite
# des Blender-Renders skaliert und an dessen Unterkante ausgerichtet, damit Grundfläche und Fußpunkt im Spiel gleich bleiben.
import sys,os,json
import numpy as np
from PIL import Image,ImageFilter
rd,out=sys.argv[1],sys.argv[2];meta=json.load(open(os.path.join(rd,'meta.json')));os.makedirs(out,exist_ok=True);M2={}
for arg in sys.argv[3:]:
    n,f=arg.split('=',1);k='iso_'+n
    a=np.asarray(Image.open(f).convert('RGB')).astype(float);r,g,b=a[...,0],a[...,1],a[...,2]
    mag=np.clip((np.minimum(r,b)-g-25)/60,0,1)*np.clip(1-(np.abs(r-b)-45)/60,0,1)          # wie stark magentafarben
    sh=np.clip(1-np.maximum(r,b)/235,0,1)                                              # Schatten = dunkles Magenta
    alpha=(1-mag)*255+mag*sh*200;alpha=np.where(alpha<24,0,alpha)
    rgb=a.copy()
    for c in range(3):rgb[...,c]=np.where(mag>0,a[...,c]*(1-mag),a[...,c])            # Hintergrund/Schatten schwarz
    edge=(mag>0)&(mag<1);rgb[...,0]=np.where(edge,np.minimum(rgb[...,0],g+30),rgb[...,0]);rgb[...,2]=np.where(edge,np.minimum(rgb[...,2],g+30),rgb[...,2])
    im=Image.fromarray(np.dstack([rgb,alpha]).clip(0,255).astype('uint8'),'RGBA')
    solid=Image.fromarray(((1-mag)*255).astype('uint8')).point(lambda v:255 if v>128 else 0)
    bb=solid.getbbox();bbA=im.split()[3].point(lambda v:255 if v>12 else 0).getbbox()
    # Breite des Gebäudes (ohne Schatten) = Breite des Blender-Renders (ohne Schatten links ist das Render ebenfalls bis zum Objekt beschnitten)
    o=meta[k];W=o['w'];s=W/(bb[2]-bb[0])*.97
    im=im.crop(bbA);im=im.resize((max(1,int(im.width*s)),max(1,int(im.height*s))),Image.LANCZOS)
    # Unterkante: Objektunterkante im neuen Bild auf Unterkante des Originals (ay + Rest unter Fußpunkt bleibt gleich)
    by=(bb[3]-bbA[1])*s;bx=(bb[0]-bbA[0])*s
    ay=by-(o['h']-o['ay'])*1.0;ax=bx+o['ax']
    im.save(os.path.join(out,k+'.png'));M2[k]={'w':im.width,'h':im.height,'ax':round(ax,1),'ay':round(ay,1)};print('ok',n,M2[k],'(alt',o,')')
json.dump(M2,open(os.path.join(out,'meta.json'),'w'),indent=0)
