# Stellt Bild-KI-Objekte (Bäume, Felsen, Kristalle ...) auf Magenta frei und bringt sie auf Spielgröße.
#   python3 key_sprites.py <zielordner> <breite> [schatten=0|1] name=datei [name=datei ...]
# Ohne Schatten wird auf das Objekt selbst zugeschnitten (das Spiel zeichnet eigene Schatten); Fußpunkt = Mitte der Unterkante.
import sys,os,json
import numpy as np
from PIL import Image
out,W=sys.argv[1],int(sys.argv[2]);args=sys.argv[3:];shadow=0
if args and args[0].startswith('schatten='):shadow=int(args.pop(0).split('=')[1])
os.makedirs(out,exist_ok=True);mf=os.path.join(out,'meta.json');M=json.load(open(mf)) if os.path.exists(mf) else {}
for arg in args:
    n,f=arg.split('=',1)
    a=np.asarray(Image.open(f).convert('RGB')).astype(float);r,g,b=a[...,0],a[...,1],a[...,2]
    mag=np.clip((np.minimum(r,b)-g-25)/60,0,1)*np.clip(1-(np.abs(r-b)-45)/60,0,1)
    sh=np.clip(1-np.maximum(r,b)/235,0,1)
    alpha=(1-mag)*255+(mag*sh*200 if shadow else 0);alpha=np.where(alpha<24,0,alpha)
    rgb=a.copy()
    for c in range(3):rgb[...,c]=np.where(mag>0,a[...,c]*(1-mag),a[...,c])
    edge=(mag>0)&(mag<1);rgb[...,0]=np.where(edge,np.minimum(rgb[...,0],g+30),rgb[...,0]);rgb[...,2]=np.where(edge,np.minimum(rgb[...,2],g+30),rgb[...,2])
    # Rosa Saum entfernen: Erde/Fels hat nie mehr Blau als Grün -> solche Pixel sind mit Magenta vermischt
    pink=np.clip((rgb[...,2]-rgb[...,1]+2)/22,0,1)*np.clip((rgb[...,0]-rgb[...,1])/20,0,1)
    rgb[...,2]=np.where(pink>0,np.minimum(rgb[...,2],rgb[...,1]*.85),rgb[...,2]);rgb[...,0]=np.where(pink>0,np.minimum(rgb[...,0],rgb[...,1]*1.3),rgb[...,0])
    alpha=alpha*(1-pink*.85)
    # weicher Rand: harte Kanten des Bodenflecks ausblenden
    from PIL import ImageFilter
    m0=Image.fromarray((alpha>128).astype('uint8')*255).filter(ImageFilter.GaussianBlur(max(2,a.shape[1]*.012)))
    alpha=np.minimum(alpha,np.clip((np.asarray(m0).astype(float)-40)*1.6,0,255))
    im=Image.fromarray(np.dstack([rgb,alpha]).clip(0,255).astype('uint8'),'RGBA')
    solid=Image.fromarray(((1-mag)*255).astype('uint8')).point(lambda v:255 if v>128 else 0);bb=solid.getbbox()
    crop=im.split()[3].point(lambda v:255 if v>12 else 0).getbbox() if shadow else bb
    im=im.crop(crop);s=W/(bb[2]-bb[0]);im=im.resize((max(1,round(im.width*s)),max(1,round(im.height*s))),Image.LANCZOS)
    ax=((bb[0]+bb[2])/2-crop[0])*s;ay=(bb[3]-crop[1])*s
    im.save(os.path.join(out,n+'.png'));M[n]={'w':im.width,'h':im.height,'ax':round(ax,1),'ay':round(ay,1)};print('ok',n,M[n])
json.dump(M,open(mf,'w'),indent=0)
