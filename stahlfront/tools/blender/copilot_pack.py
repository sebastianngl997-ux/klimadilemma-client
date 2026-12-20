# Baut ein Paket zum Übermalen in Windows Copilot (oder einer anderen Bild-KI):
#   python3 copilot_pack.py <renderordner> <zielordner>
# Jedes Render wird mittig auf eine 1024x1024-Fläche in reinem Magenta gesetzt; die Lage merkt sich placement.json.
import sys,os,json
from PIL import Image
src,dst=sys.argv[1],sys.argv[2];os.makedirs(dst,exist_ok=True);P={}
for f in sorted(os.listdir(src)):
    if not f.startswith('iso_') or not f.endswith('.png'):continue
    im=Image.open(os.path.join(src,f)).convert('RGBA');s=min(860/im.width,860/im.height);w,h=int(im.width*s),int(im.height*s)
    c=Image.new('RGBA',(1024,1024),(255,0,255,255));x,y=(1024-w)//2,(1024-h)//2;c.alpha_composite(im.resize((w,h),Image.LANCZOS),(x,y))
    n=f[4:-4];c.convert('RGB').save(os.path.join(dst,n+'.png'));P[n]={'x':x,'y':y,'w':w,'h':h}
json.dump(P,open(os.path.join(dst,'placement.json'),'w'),indent=1);print(len(P),'Bilder')
