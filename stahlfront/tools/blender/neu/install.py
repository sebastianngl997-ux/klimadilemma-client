# Fertige Blätter (*.webp + *.meta.json) ins Spiel übernehmen: python3 install.py <renderordner>
import sys,os,json,re,glob,shutil
src=sys.argv[1];root=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..');gen=os.path.join(root,'assets','gen')
p=os.path.join(root,'index.html');s=open(p).read();m=re.search(r'/\*ASSETS\*/const ASSETS=(\{.*?\});/\*/ASSETS\*/',s);A=json.loads(m.group(1));n=0;weg=[]
for f in sorted(glob.glob(os.path.join(src,'*.meta.json'))):
    for k,v in json.load(open(f)).items():
        w=os.path.join(src,k+'.webp')
        if not os.path.exists(w):continue
        shutil.copy(w,os.path.join(gen,k+'.webp'));A[k]=v;n+=1;o=os.path.join(gen,k+'.png')
        if os.path.exists(o):os.remove(o);weg.append(k)
s=s[:m.start(1)]+json.dumps(A,separators=(',',':'))+s[m.end(1):];open(p,'w').write(s);print(n,'Blätter eingetragen, ersetzt:',weg)
