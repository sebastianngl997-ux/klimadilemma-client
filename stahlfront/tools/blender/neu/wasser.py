# Wasserfassungen: Schwimmpanzer mit Ketten unter der Wasserlinie, getauchtes U-Boot ohne Schaumrand und Schatten
import bpy,bmesh,math
import kit,units,schiffe
from mathutils import Vector
WL=.188   # Wasserlinie des Schwimmpanzers über dem Kettenboden
def amphw(T,B):
    L=kit.CUR;r=units.V['amph'](T,B);kit.group(L);F=kit.fuse(L);P=[]
    for o in F:
        bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=(0,0,WL),plane_no=(0,0,1),clear_inner=True)
        P+=[(v.co.x,v.co.y) for v in bm.verts if v.co.z<WL+.004];bmesh.ops.translate(bm,verts=bm.verts[:],vec=(0,0,-WL));bm.to_mesh(o.data);bm.free()
    for o in T+B:o.location.z-=WL
    P=sorted(set((round(x,3),round(y,3)) for x,y in P));cr=lambda o,a,b:(a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0])
    def half(Q):
        h=[]
        for p in Q:
            while len(h)>1 and cr(h[-2],h[-1],p)<=0:h.pop()
            h.append(p)
        return h[:-1]
    C=half(P)+half(P[::-1]);D=[]   # Hülle gegen den Uhrzeigersinn, gleichmäßig unterteilt
    for i,a in enumerate(C):
        b=C[(i+1)%len(C)];n=max(1,int(math.dist(a,b)/.05));D+=[(a[0]+(b[0]-a[0])*k/n,a[1]+(b[1]-a[1])*k/n) for k in range(n)]
    L[:]=F;kit.group(L);schiffe.schaum(D,.02);r=dict(r);r.update(sea=1,na=1,anim=lambda p,n:None);return r   # anim: nicht noch einmal verschmelzen
def subw(T,B):
    s=schiffe.schaum;schiffe.schaum=lambda *a,**k:None
    try:r=dict(units.V['sub'](T,B))
    finally:schiffe.schaum=s
    r['nosh']=1;return r
units.V['amphw']=amphw;units.V['subw']=subw;units.STY.setdefault('subw',units.STY.get('sub','A'))
