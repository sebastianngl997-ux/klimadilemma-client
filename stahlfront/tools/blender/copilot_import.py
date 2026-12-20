# Liest übermalte Bilder zurück:  python3 copilot_import.py <paketordner> <renderordner> <bild.png ...>
# Der Dateiname muss mit dem Gebäudenamen beginnen (z. B. hq.png, hq_copilot.jpg). Das Ergebnis wird exakt auf den
# Umriss des Blender-Renders zugeschnitten (gleiche Größe, gleicher Fußpunkt) und ersetzt iso_<name>.png im Renderordner.
import sys,os,json
from PIL import Image,ImageFilter
pk,rd=sys.argv[1],sys.argv[2];P=json.load(open(os.path.join(pk,'placement.json')))
for f in sys.argv[3:]:
    base=os.path.basename(f).split('.')[0];n=max((k for k in P if base==k or base.startswith(k+'_')),key=len,default=None)
    if not n:print('unbekannt',f);continue
    p=P[n];im=Image.open(f).convert('RGB').resize((1024,1024),Image.LANCZOS).crop((p['x'],p['y'],p['x']+p['w'],p['y']+p['h']))
    orig=Image.open(os.path.join(rd,'iso_'+n+'.png')).convert('RGBA');im=im.resize(orig.size,Image.LANCZOS)
    a=orig.split()[3].filter(ImageFilter.MinFilter(3))               # Umriss vom Original, leicht eingezogen gegen Magenta-Säume
    px=im.load()
    for y in range(im.height):
        for x in range(im.width):
            r,g,b=px[x,y]
            if r>180 and b>180 and g<110:px[x,y]=(r//3,g,b//3)        # Magenta-Reste abdunkeln
    out=im.convert('RGBA');out.putalpha(a);out.save(os.path.join(rd,'iso_'+n+'.png'));print('ok',n)
