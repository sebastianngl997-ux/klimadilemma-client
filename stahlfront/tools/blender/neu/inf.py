# Infanterie als 3D-Figuren mit Haltungen: 0 steht, 1-6 läuft, 7 Anschlag, 8 liegt. Maße in Metern, SC = Feldkanten je Meter
from kit import *
import kit
from units import V,G,STY
STY.update(flame='G',cyborg='G',dog='G')
SC=.16;NA=9
C=dict(rough=.95,wear=.12,var=.16,grime=.6,oil=0,dust=.35)
kit.DEF.update({
 'clA':dict(C,col=(.215,.185,.115),edge=(.3,.27,.2),camo=(((.1,.095,.055),4.5,.54),((.3,.265,.18),6,.6))),'clG':dict(C,col=(.05,.045,.042),edge=(.12,.11,.1),camo=(((.09,.028,.018),4.5,.57),((.02,.02,.021),6,.6))),
 'veA':dict(C,col=(.12,.12,.075),edge=(.3,.29,.22),rough=.8),'veG':dict(C,col=(.03,.029,.03),edge=(.16,.14,.13),rough=.7),
 'binde':dict(C,col=(.02,.12,.95),edge=(.05,.2,1),dust=0,grime=.1),'skin':dict(C,col=(.42,.24,.15),edge=(.5,.32,.22),dust=0,grime=.5),'coat':dict(C,col=(.035,.037,.045),edge=(.09,.09,.1)),'wht':dict(C,col=(.62,.62,.6),edge=(.75,.75,.75),dust=.1),
 'fur':dict(C,col=(.09,.05,.028),edge=(.2,.13,.08)),'belly':dict(C,col=(.25,.16,.09),edge=(.3,.2,.12)),'boot':dict(C,col=(.035,.028,.022),edge=(.12,.1,.08)),'orn':dict(C,col=(.36,.15,.03),edge=(.6,.42,.2),wear=.35)})
v3=lambda *a:Vector(a)
def rod(a,b,r,m,r2=None,seg=10):
    d=b-a
    if d.length<1e-4:return
    o=cyl(0,0,0,r,d.length,'z',m,seg,r2=r2,bev=.012);o.data.transform(Matrix.Translation(a)@d.to_track_quat('Z','Y').to_matrix().to_4x4());return o
def ik(a,b,l1,l2,pole):
    """Ellbogen/Knie zwischen a und b"""
    d=b-a;L=min(d.length,(l1+l2)*.995);u=d.normalized();h=(l1*l1-l2*l2+L*L)/(2*L);k=math.sqrt(max(0,l1*l1-h*h));p=(pole-u*pole.dot(u)).normalized();return a+u*h+p*k,a+u*L
def gun(kind,M,fire=False):
    """Waffe entlang +x, Griff im Ursprung"""
    def f():
        if kind=='rifle':
            box(.14,0,-.02,.5,.055,.1,'gun',.012);box(-.24,0,-.05,.28,.05,.1,'gun',.012);cyl(.36,0,.03,.018,.36,'x','gun',8);box(.12,0,-.16,.06,.04,.16,'gun',.008);box(.1,0,.085,.18,.04,.05,'steel',.008);cyl(.68,0,.03,.028,.07,'x','gun',8)
        elif kind=='sniper':
            box(.1,0,-.02,.5,.055,.09,'gun',.012);box(-.28,0,-.06,.32,.05,.12,'gun',.012);cyl(.34,0,.03,.018,.66,'x','gun',8);cyl(.0,0,.13,.035,.28,'x','gun',10);cyl(.98,0,.03,.03,.1,'x','gun',8)
        elif kind=='rocket':
            cyl(-.62,0,.02,.085,1.3,'x','veA' if not G() else 'veG',14);cyl(-.72,0,.02,.11,.12,'x','gun',14,r2=.085);cyl(.66,0,.02,.1,.07,'x','gun',14);cyl(.7,0,.02,.06,.16,'x','team',12,r2=.01);box(.12,0,-.14,.05,.05,.16,'gun',.01);box(.2,.1,.06,.16,.08,.1,'steel',.01)
        elif kind=='flame':
            cyl(-.2,0,0,.05,.55,'x','gun',10);cyl(.35,0,0,.028,.4,'x','steel',8);cyl(.72,0,0,.05,.1,'x','gun',10);box(.02,0,-.14,.05,.04,.14,'gun',.008);ball(.86,0,0,.035,'hot',seg=10)
        elif kind=='gatl':
            box(-.05,0,-.09,.34,.17,.18,'gun',.02);[cyl(.1,math.cos(i*1.571)*.045,math.sin(i*1.571)*.045,.02,.6,'x','steel',8) for i in range(4)];cyl(.55,0,0,.08,.05,'x','gun',12);cyl(.18,0,0,.085,.05,'x','gun',12)
        elif kind=='case':
            box(0,0,-.34,.42,.14,.28,'steel',.02);box(0,0,-.2,.43,.15,.04,'team',.005);tube([(-.08,0,-.05),(-.08,0,0),(.08,0,0),(.08,0,-.05)],.018,'gun')
        elif kind=='med':
            box(0,0,-.36,.4,.18,.3,'wht',.02)
            for s in(-1,1):box(0,s*.093,-.27,.16,.012,.05,'red',0);box(0,s*.093,-.32,.05,.012,.16,'red',0)
        elif kind=='pistol':box(.09,0,.0,.24,.04,.06,'gun',.008);box(0,0,-.1,.06,.04,.12,'gun',.008)
    xf(f,M)
W={'rifle':'rifle','grena':'mort','rocket':'rocket','eng':'case','spy':'pistol','medic':'med','hero':'sniper','flame':'flame','cyborg':'gatl'}
def figur(kind,p):
    g=G();cl='clG' if g else 'clA';ve='veG' if g else 'veA';w=W[kind];big={'cyborg':1.17,'hero':1.06}.get(kind,1);aim=p==7;dead=p==8;walk=1<=p<=6;ph=2*math.pi*(p-1)/6 if walk else 0
    if kind=='spy':cl=ve='coat'
    if kind=='cyborg':cl='veG';ve='steel'
    leg=cl if kind!='cyborg' else 'gun';kneel=aim and kind=='grena';bob=.03*abs(math.cos(ph)) if walk else 0;hz=(.93 if not kneel else .55)+bob-(.02 if aim else 0);lean=.1 if walk else .06 if aim else 0
    tw=math.sin(ph)*.18 if walk else (.35 if aim and w in('rifle','sniper','flame','gatl') else 0)
    # Beine
    for s in(-1,1):
        a=ph+(0 if s>0 else math.pi);hip=v3(0,s*.11,hz)
        if walk:sx=math.sin(a)*.42;up=max(0,math.cos(a))*.2;ft=v3(sx-.04,s*.12,.09+up);pit=-math.sin(a)*22+(up>.05)*18
        elif kneel:ft=v3(.32,s*.16,.09) if s>0 else v3(-.42,s*.14,.1);pit=0 if s>0 else 60
        elif aim:ft=v3(.26 if s>0 else -.24,s*.17,.09);pit=0
        else:ft=v3(.04 if s>0 else -.03,s*.15,.09);pit=0
        if dead:ft=v3(.02+s*.12,s*.26,.09)
        kn,ft=ik(hip,ft,.45,.45,v3(1,s*.12,0));rod(hip,kn,.105*(1.1 if kind=='cyborg' else 1),leg,.08);rod(kn,ft,.078,leg,.06);ball(*kn,.085,ve if kind!='spy' else cl,seg=10)
        xf(lambda:(box(.06,0,-.1,.3,.12,.12,'boot',.03),cyl(0,0,-.03,.075,.16,'z','boot',10)),Matrix.Translation(ft)@Matrix.Rotation(math.radians(pit),4,'Y'))
    # Rumpf
    B=Matrix.Translation((0,0,hz))@Matrix.Rotation(lean,4,'Y')@Matrix.Rotation(tw,4,'Z');at=lambda *q:B@Vector(q)
    def rumpf():
        box(0,0,-.08,.23,.36,.16,cl,.05);box(0,0,.05,.22,.35,.2,cl,.05)
        box(0,0,.2,.29,.44,.3,ve,.07);box(0,0,-.03,.26,.39,.06,'boot',.015)                              # Weste, Koppel
        if kind!='spy':[box(.14,y,.02,.07,.09,.12,ve,.015) for y in(-.12,0,.12)]
        box(.148,0,.28,.02,.2,.14,'team',.008)                                                              # Teamfarbe auf Brust
        if kind=='flame':[cyl(-.24,s*.1,.0,.09,.5,'z','team' if s>0 else 'red',14) for s in(-1,1)];[ball(-.24,s*.1,.5,.09,'steel',seg=12) for s in(-1,1)];tube([(-.24,0,.02),(-.1,-.3,-.05),(.2,-.25,.1)],.02,'rub')
        elif kind=='eng':box(-.25,0,.02,.2,.36,.46,'orn',.03);box(-.36,0,.12,.03,.22,.2,'gun',.01);cyl(-.24,.12,.48,.012,.4,'z','gun',6);cyl(-.22,-.12,.48,.03,.12,'z','lit',8)
        elif kind=='medic':box(-.24,0,.05,.17,.36,.4,'wht',.03);box(-.33,0,.21,.015,.24,.07,'red',0);box(-.33,0,.125,.015,.07,.24,'red',0)
        elif kind=='grena':
            box(-.22,0,.05,.14,.3,.34,ve,.03);box(-.295,0,.08,.02,.27,.26,'team',.01)
            if not aim:xf(lambda:(cyl(0,0,-.55,.075,1.1,'z','gun',14),cyl(0,0,-.6,.15,.05,'z','steel',12)),Matrix.Translation((-.33,0,.3))@Matrix.Rotation(.6,4,'X'))
        elif kind=='cyborg':box(-.24,0,.06,.18,.34,.4,'gun',.03);[cyl(-.33,s*.09,.38,.045,.2,'z','rust',8) for s in(-1,1)];ball(.15,0,.13,.05,'hot',seg=10)
        elif kind=='spy':cyl(0,0,-.5,.3,.55,'z','coat',12,r2=.2)
        else:box(-.22,0,.06,.15,.32,.36,ve,.03);roll(-.24,0,.46,.36,.06,'canv');box(-.3,0,.09,.025,.29,.28,'team',.015)
        for s in(-1,1):ball(0,s*.25,.43,.125,'team' if kind not in('spy',) else cl,(1,.95,.9),14)            # Schulterstücke in Teamfarbe
        cyl(0,0,.5,.06,.1,'z','skin',10)
    xf(rumpf,B)
    H=B@Matrix.Translation((.02,0,.68))@Matrix.Rotation(-tw*.8,4,'Z')@Matrix.Rotation(-lean,4,'Y')
    def kopf():
        ball(0,0,0,.115,'skin' if kind!='cyborg' else 'steel',(1,.88,1.12),16)
        if kind=='hero':ball(-.01,.02,.06,.135,'red',(1.05,1.05,.62),14);box(.09,0,-.0,.05,.16,.035,'dark',.01)
        elif kind=='spy':cyl(0,0,.07,.21,.02,'z','coat',18);cyl(0,0,.08,.125,.11,'z','coat',16,r2=.11);cyl(0,0,.085,.128,.03,'z','team',16)
        elif kind=='cyborg':ball(-.02,0,.03,.14,'gun',(1,.95,.95),14);box(.1,0,.0,.06,.2,.04,'hot',.01)
        elif kind=='flame':ball(-.01,0,.02,.155,ve,(1,.95,1),14);box(.1,0,-.01,.07,.19,.07,'glass',.02);cyl(.12,0,-.1,.045,.07,'x','gun',10)
        else:
            hm={'medic':'wht','eng':'orn'}.get(kind,ve);ball(-.01,0,.035,.158,hm,(1.08,.98,.95),16,True);cyl(-.01,0,.015,.17,.055,'z','team' if hm==ve else hm,18);box(.13,0,.03,.05,.17,.05,'glass',.015)
            if kind=='medic':box(0,0,.18,.13,.04,.012,'red',0);box(0,0,.18,.04,.13,.012,'red',0)
            else:box(-.01,0,.165,.24,.06,.03,'team',.008)
            box(.07,0,-.1,.09,.13,.07,ve,.02)
    xf(kopf,H)
    # Arme und Waffe
    sh=[at(0,-.25,.42),at(0,.25,.42)]
    if w in('rifle','sniper','flame','gatl'):
        if aim:M=Matrix.Translation(v3(.2,-.16,hz+(.42 if w not in('flame','gatl') else .12)))
        else:M=B@Matrix.Translation((.2,-.17,.1))@Matrix.Rotation(.62 if w!='gatl' else .1,4,'Z')@Matrix.Rotation(.32 if w!='gatl' else .1,4,'Y')
        hr,hl=M@v3(.0,0,-.07),M@v3(.34,0,-.03)
    elif w=='rocket':
        M=(Matrix.Translation(v3(.05,-.2,hz+.62)) if aim else B@Matrix.Translation((.0,-.24,.6))@Matrix.Rotation(-.22,4,'Y'));hr,hl=M@v3(.12,0,-.1),M@v3(.32,.04,-.05)
    elif w=='mort':
        M=None;hr,hl=(v3(.55,-.12,.62),v3(.52,.14,.75)) if aim else (at(.16+math.sin(ph)*.2,-.3,-.02),at(.16-math.sin(ph)*.2,.3,-.02))
        if aim:xf(lambda:(cyl(0,0,0,.08,.95,'z','gun',14),cyl(0,0,.5,.095,.06,'z','team',14),cyl(0,0,-.03,.2,.05,'z','steel',14)),Matrix.Translation((.55,0,.05))@Matrix.Rotation(.42,4,'Y'));[rod(v3(.85,0,.62),v3(1.12,s*.22,.02),.022,'steel') for s in(-1,1)]
    elif w=='pistol':
        M=Matrix.Translation(v3(.62,-.12,hz+.42)) if aim else Matrix.Translation(at(.14+math.sin(ph)*.2,-.32,-.12))@Matrix.Rotation(1.0,4,'Y');hr=M@v3(0,0,-.05);hl=v3(.58,-.06,hz+.36) if aim else at(.05-math.sin(ph)*.22,.32,-.1)
    else:
        hr=at(.04+math.sin(ph)*.14,-.36,-.12);M=Matrix.Translation(hr);hl=at(.06-math.sin(ph)*.24,.32,-.08)
        if aim:hl=v3(.5,.18,hz+.12);hr=v3(.48,-.18,hz+.08);M=Matrix.Translation(v3(.15,-.42,.42))
    if dead and M:M=Matrix.Translation(v3(.1,-.55,.9))@Matrix.Rotation(-1.4,4,'Y')
    if dead:hr,hl=at(.1,-.6,.2),at(.05,.5,.62)
    if M and w in('rifle','sniper','flame','gatl','rocket','case','med','pistol') and not(kind=='hero' and False):gun(w,M)
    for a,h,s in((sh[0],hr,-1),(sh[1],hl,1)):
        am=cl if kind not in('hero','cyborg') else ('skin' if kind=='hero' else 'steel');el,h=ik(a,h,.31,.3,v3(-.35,s*.7,-1));rod(a,el,.075*(1.2 if kind=='cyborg' else 1),am,.062);rod(el,h,.06,am,.05);ball(*el,.066,ve,seg=8);ball(*h,.058,'boot' if kind!='cyborg' else 'gun',seg=8)
    return big
def hund(p):
    aim=p==7;dead=p==8;walk=1<=p<=6;ph=2*math.pi*(p-1)/6;z=.52+(.05*math.sin(ph) if walk else 0);pit=.12*math.cos(ph) if walk else -.1 if aim else 0;B=Matrix.Translation((0,0,z))@Matrix.Rotation(pit,4,'Y')
    def leib():
        ball(-.2,0,.0,.17,'fur',(1.35,.85,1),16);ball(.18,0,.03,.2,'fur',(1.25,.9,1.05),16);rod(v3(-.3,0,0),v3(.25,0,.02),.15,'fur',.17,14);box(.05,0,.08,.36,.33,.12,'team',.05)
        rod(v3(.32,0,.08),v3(.52,0,.28),.11,'fur',.09);ball(.58,0,.32,.115,'fur',(1.1,.9,1),14);rod(v3(.6,0,.29),v3(.82,0,.25),.07,'belly',.045);ball(.83,0,.265,.03,'dark',seg=8);[mesh([(.5,s*.03,.4),(.58,s*.05,.4),(.52,s*.1,.39),(.52,s*.075,.53)],[(0,1,2),(0,1,3),(1,2,3),(2,0,3)],'fur',0) for s in(-1,1)]
        cyl(.42,0,.12,.105,.05,Matrix.Rotation(.8,4,'Y'),'gun',12);rod(v3(-.42,0,.05),v3(-.72,0,.2),.035,'fur',.018)
    xf(leib,B)
    for i,(x,y) in enumerate(((.24,.1),(.24,-.1),(-.3,.1),(-.3,-.1))):
        a=ph+(0,.5,math.pi,math.pi+.5)[i];h=B@v3(x,y,-.05);f=v3(x+(math.sin(a)*.3 if walk else .02),y,.05+(max(0,math.cos(a))*.16 if walk else 0));k,f=ik(h,f,.26,.26,v3(-1 if i>1 else 1,0,0)*(-1 if i<2 else 1));rod(h,k,.07,'fur',.05);rod(k,f,.045,'fur',.035);ball(f.x+.03,f.y,f.z-.01,.05,'belly',(1.4,1,.7),8)
    return 1.0
def mach(kind):
    def bau(T,B):
        H=kit.CUR;sets=[]
        for p in range(NA):
            A=[];kit.group(A);b=hund(p) if kind=='dog' else figur(kind,p);A2=kit.fuse(A);o=A2[0]
            if p==8:o.data.transform(Matrix.Translation((.8,0,.2) if kind!='dog' else (0,.5,.17))@(Matrix.Rotation(-math.pi/2,4,'Y') if kind!='dog' else Matrix.Rotation(math.pi/2,4,'X')))
            o.data.transform(Matrix.Scale(b,4));sets.append(A2);H.extend(A2)
        def anim(p,n):
            for i,A in enumerate(sets):
                for o in A:o.visible_camera=i==p;o.hide_render=i!=p
        return dict(na=NA,anim=anim,s=SC)
    return bau
for k in list(W)+['dog']:V[k]=mach(k)
