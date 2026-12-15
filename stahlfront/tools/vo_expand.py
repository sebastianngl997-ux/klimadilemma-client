#!/usr/bin/env python3
"""Erweitert assets/vo/lines.json: Zeilen mit Himmelsrichtungs-Platzhalter {dir:key}
werden in acht Varianten (id_Osten, id_Norden, ...) aufgeteilt, damit jede Richtung
eine eigene Aufnahme bekommen kann. Idempotent."""
import json,re,os
P=os.path.join(os.path.dirname(__file__),'..','assets','vo','lines.json')
HIM=['Osten','Südosten','Süden','Südwesten','Westen','Nordwesten','Norden','Nordosten']
L=json.load(open(P));out=[]
for x in L:
  if '{dir:' in x['x']:
    for w in HIM:
      y=dict(x);y['id']=x['id']+'_'+w;y['x']=re.sub(r'\{dir:\w+\}',w,x['x']);out.append(y)
  else:out.append(x)
json.dump(out,open(P,'w'),ensure_ascii=False,indent=0);print(len(out),'Zeilen')
