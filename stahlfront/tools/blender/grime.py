# Verschmutzt gerenderte Ruinenbilder: Rußflecken, Schmutz von unten, gedämpfte Farben.  python3 grime.py <png ...>
import sys,random
from PIL import Image,ImageFilter,ImageChops,ImageEnhance
K=1.0
args=sys.argv[1:]
if args and args[0].startswith('--k='):K=float(args[0][4:]);args=args[1:]
for f in args:
    im=Image.open(f).convert('RGBA');w,h=im.size;r=random.Random(f)
    n=Image.effect_noise((w,h),60).convert('L').filter(ImageFilter.GaussianBlur(3))
    n2=Image.effect_noise((w,h),90).convert('L')
    base=ImageEnhance.Color(im.convert('RGB')).enhance(1-.28*K)
    soot=Image.new('L',(w,h),0)
    for y in range(h):
        v=int(max(0,(y/h-.45))*170*K)
        soot.paste(v,(0,y,w,y+1))
    m=ImageChops.add(ImageChops.multiply(n,soot),n2.point(lambda v:40 if v>215 else 0))
    dark=Image.new('RGB',(w,h),(38,32,26))
    out=Image.composite(dark,base,m.point(lambda v:min(int(160*K),int(v*K))))
    out=ImageChops.multiply(out,n.point(lambda v:int(255-(55-v//5)*K)).convert('RGB'))
    res=out.convert('RGBA');res.putalpha(im.split()[3]);res.save(f)
