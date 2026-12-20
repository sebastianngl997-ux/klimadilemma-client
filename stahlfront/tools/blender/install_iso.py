# Kopiert gerenderte Iso-Bilder nach assets/gen und trägt Größe + Fußpunkt in ASSETS (index.html) ein.
#   python3 install_iso.py <renderordner>
import sys,os,json,re,shutil
src=sys.argv[1];root=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..');meta=json.load(open(os.path.join(src,'meta.json')))
p=os.path.join(root,'index.html');s=open(p).read();m=re.search(r'/\*ASSETS\*/const ASSETS=(\{.*?\});/\*/ASSETS\*/',s);A=json.loads(m.group(1))
for k,v in meta.items():
    f=os.path.join(src,k+'.png')
    if os.path.exists(f):shutil.copy(f,os.path.join(root,'assets','gen',k+'.png'));A[k]=v
s=s[:m.start(1)]+json.dumps(A,separators=(',',':'))+s[m.end(1):];open(p,'w').write(s);print(len(meta),'Bilder eingetragen')
