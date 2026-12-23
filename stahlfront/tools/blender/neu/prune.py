# Entfernt alte Bilder, für die es neue Blätter gibt (aus assets/gen und dem ASSETS-Verzeichnis in index.html).
# Aufruf: python3 prune.py [--los]   (ohne --los nur auflisten)
import re,json,os,sys
H=os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..','..'));P=H+'/index.html'
s=open(P,encoding='utf8').read();m=re.search(r'const ASSETS=(\{.*?\});/\*/ASSETS',s);A=json.loads(m.group(1))
g2=lambda k:A.get(k,{}).get('g')==2
D=[]
for k in A:
    if g2(k):continue
    if re.match(r'iso_(rock|sk)_|iso_(wall|sand)_[xy]|obj_cry_[nr]\d|obj_scree',k):D.append(k);continue
    if re.fullmatch(r'iso_[a-z0-9]+(_o)?',k) and g2(re.sub('_o$','',k)+'_f0'):D.append(k);continue
    q=re.fullmatch(r'unit_([a-z]+)(_f[01])?_vt?',k)
    if q and (g2('unit_%s_f0_v'%q[1]) or g2('unit_%s_v'%q[1])):D.append(k)
F=set(os.listdir(H+'/assets/gen'));W=[f for f in F if f.rsplit('.',1)[0] not in A]
print(len(D),'alte Blätter:',' '.join(D));print('Dateien ohne Eintrag:',W)
if '--los' in sys.argv:
    for k in D:
        A.pop(k);f=H+'/assets/gen/'+k+'.png'
        if os.path.exists(f):os.remove(f)
    open(P,'w',encoding='utf8').write(s[:m.start(1)]+json.dumps(A,separators=(',',':'),ensure_ascii=False)+s[m.end(1):])
    print('übrig',len(A),'Einträge,',len(os.listdir(H+'/assets/gen')),'Dateien')
