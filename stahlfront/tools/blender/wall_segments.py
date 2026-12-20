# Zerlegt ein längliches, schräg (oben links -> unten rechts) laufendes Mauer-/Sandsackbild auf Magenta in Baukastenteile:
#   python3 wall_segments.py <bild> <name> <zielordner> [felder=3]
# Ergebnis: iso_<name>_x0..x2 (gerade Stücke, nacheinander nahtlos), iso_<name>_xa / _xb (Anfangs-/Endstück) und dieselben
# gespiegelt als _y.. für die andere Richtung. Jedes Stück ist genau ein Feld breit (doppelte Auflösung) mit Fußpunkt auf der Mauerachse.
import sys,os,json,math
import numpy as np
from PIL import Image,ImageOps
src,name,out=sys.argv[1],sys.argv[2],sys.argv[3];N=float(sys.argv[4]) if len(sys.argv)>4 else 3
os.makedirs(out,exist_ok=True);mf=os.path.join(out,'meta.json');M=json.load(open(mf)) if os.path.exists(mf) else {}
a=np.asarray(Image.open(src).convert('RGB')).astype(float);r,g,b=a[...,0],a[...,1],a[...,2]
mag=np.clip((np.minimum(r,b)-g-25)/60,0,1)*np.clip(1-(np.abs(r-b)-45)/60,0,1);sh=np.clip(1-np.maximum(r,b)/235,0,1)
alpha=(1-mag)*255+mag*sh*200;alpha=np.where(alpha<24,0,alpha)
rgb=a*(1-mag[...,None]);img=Image.fromarray(np.dstack([rgb,alpha]).clip(0,255).astype('uint8'),'RGBA')
solid=(mag<.5)
cols=np.where(solid.any(0))[0];x0,x1=cols.min(),cols.max()
bot=np.array([np.where(solid[:,x])[0].max() if solid[:,x].any() else -1 for x in range(a.shape[1])])
TS=40;IA=math.sqrt(.5);SEG=2*IA*TS                                   # Feldbreite auf dem Bildschirm (doppelte Auflösung)
Wsrc=(x1-x0)/(N+.35)                                                 # Quellpixel je Feld (Dicke der Mauer abgezogen)
s=SEG/Wsrc
def axis_y(cx):                                                      # Fußpunkt der Mauerachse in Spalte cx
    xs=np.arange(int(cx-Wsrc/2),int(cx+Wsrc/2));ys=bot[xs];ys=ys[ys>0]
    return float(np.median(ys))-Wsrc*.22
def strip(cx,key):
    l,rr=int(round(cx-Wsrc/2)),int(round(cx+Wsrc/2));col=np.asarray(img)[:,l:rr,3]
    rows=np.where(col.max(1)>10)[0];t,bm=rows.min(),rows.max()+1
    piece=img.crop((l,t,rr,bm));w,h=max(1,round(piece.width*s)),max(1,round(piece.height*s));piece=piece.resize((w,h),Image.LANCZOS)
    ay=(axis_y(cx)-t)*s;ax=w/2
    piece.save(os.path.join(out,f'iso_{name}_{key}.png'));M[f'iso_{name}_{key}']={'w':w,'h':h,'ax':round(ax,1),'ay':round(ay,1)}
    m=ImageOps.mirror(piece);k2=key.replace('x','y',1);m.save(os.path.join(out,f'iso_{name}_{k2}.png'));M[f'iso_{name}_{k2}']={'w':w,'h':h,'ax':round(w-ax,1),'ay':round(ay,1)}
mid=(x0+x1)/2
for i in range(3):strip(mid+(i-1)*Wsrc,'x%d'%i)
strip(x0+Wsrc*.5,'xa');strip(x1-Wsrc*.85,'xb')
json.dump(M,open(mf,'w'),indent=0);print('ok',name,'Wsrc',round(Wsrc,1),'scale',round(s,3))
