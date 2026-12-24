# Entwürfe aller Fahrzeuge. STYLE A = Azur-Allianz (hell, gefast, breit), G = Glut-Bund (schwarz, keilförmig, glühend)
from kit import *
import kit
V={};STY={}
def unit(f):V[f.__name__]=f;return f
def G():return kit.STYLE=='G'
def T_(L):return group(L)
def skirt(s,x0,x1,y,z0,z1,n=4,m='b',tm='team',tk=(1,),th=.022):
    """Kettenschürze aus einzelnen Platten"""
    w=(x1-x0)/n
    for i in range(n):
        x=x0+w*(i+.5);d=.02 if i in(0,n-1) else 0
        prof([(x-w*.47,z1),(x+w*.47,z1),(x+w*.47-(.05 if i==n-1 else 0),z0+d),(x-w*.47+(.05 if i==0 else 0),z0+d)],s*y-th/2,s*y+th/2,tm if i in tk else m,.004)
        for q in(-.28,.28):cyl(x+q*w,s*(y+th/2-.002),z1-.025,.007,.008,'y' ,'steel',6,cx=True,bev=0)
def spikes(P,h=.05,r=.014,m='gun'):
    for x,y,z,ang in P:cyl(x,y,z,r,h,Matrix.Rotation(math.radians(ang),4,'Y'),m,6,r2=.001,bev=0)

def tankhullA(L=.98,W=.56,h=.19,tw=.125):
    both(lambda s:track(s*(W/2-tw/2),-L/2,L/2,tw,h,6));k=h-.19
    a=W/2-tw+.005
    loft([(-L/2+.02,[(a-.02,.1),(a,.17),(a,.235),(a-.03,.255)]),(-.12,[(a,.07),(a,.17),(a,.25),(a-.03,.262)]),(L*.24,[(a,.06),(a,.17),(a,.245),(a-.03,.255)]),(L/2+.0,[(a-.03,.1),(a-.01,.13),(a-.02,.155),(a-.03,.165)])],'b')
    both(lambda s:(prof([(-L/2+.0,.208+k),(-L/2+.05,.24+k),(L/2-.13,.24+k),(L/2+.025,.2+k),(L/2+.03,.185+k),(L/2-.13,.212+k),(-L/2,.198+k)],s*(W/2-tw-.004),s*(W/2+.012),'b',.005),   # Kotflügel
      skirt(s,-L/2+.05,L/2-.1,W/2+.012,.085,.222+k,5,tk=(1,2))))
    # Bugplatten + Lampen
    both(lambda s:(lamp(L/2-.02,s*(a+.045),.235+k),box(L/2-.02,s*.09,.118,.03,.045,.03,'steel',.004)))
    box(L*.36,0,.196,.1,a*1.2,.022,'b2',.004,(0,19,0))
    # Motordeck
    both(lambda s:grille(-L*.33,s*.085,.262,.2,.13,7));box(-L*.33,0,.258,.2,.02,.012,'b',.003)
    both(lambda s:(crate(-L*.42,s*(W/2-.05),.241+k,.13,.085,.05,'b'),cyl(-L/2-.005,s*.1,.17,.026,.05,Matrix.Rotation(-math.pi/2,4,'Y'),'gun',12)))
    roll(-L/2-.0,0,.2,.2,.026)
def tankhullG(L=.98,W=.54,h=.2,tw=.12):
    both(lambda s:track(s*(W/2-tw/2),-L/2,L/2-.06,tw,h,5,rw=.066));k=h-.2
    a=W/2-tw+.005
    loft([(-L/2,[(a-.03,.09),(a,.16),(a-.02,.27),(a-.06,.285)]),(-.1,[(a,.07),(a,.17),(a-.02,.262),(a-.05,.27)]),(L*.2,[(a,.06),(a,.16),(a-.01,.235),(a-.05,.25)]),(L/2+.06,[(.02,.115),(.03,.12),(.03,.125),(.02,.128)])],'b')   # Keilbug
    both(lambda s:(prof([(-L/2-.02,.22+k),(-L/2+.02,.262+k),(L/2-.2,.255+k),(L/2+.0,.19+k),(L/2+.05,.1),(L/2-.02,.15+k),(L/2-.2,.222+k),(-L/2,.21+k)],s*(W/2-tw-.004),s*(W/2+.02),'b',.004),
      skirt(s,-L/2+.03,.24,W/2+.018,.1,.235+k,4,tk=(1,2)),spikes([(L/2+.0,s*(W/2-.05),.16+k,80),(L/2-.08,s*(W/2-.05),.215+k,60)],.07,.016),
      grille(-L*.35,s*.08,.28,.18,.1,5,glow='hot'),
      tube([(-L*.28,s*(W/2-.03),.25+k),(-L*.42,s*(W/2-.03),.31+k),(-L/2-.04,s*(W/2-.03),.34+k)],.022,'rust'),cyl(-L/2-.04,s*(W/2-.03),.34+k,.026,.03,Matrix.Rotation(-math.radians(70),4,'Y'),'gun',12),
      box(L*.3,s*.07,.196,.13,.05,.014,'b2',.003,(0,17,0)),lamp(L/2-.1,s*.1,.185,.014,'amb')))
@unit
def tank(T,B):
    if not G():
        tankhullA();T_(T);cyl(0,0,.255,.15,.03,'z','gun',24)
        plan([(.21,.07),(.13,.165),(-.13,.185),(-.25,.13)],.275,.385,'b',top=[(.14,.06),(.07,.12),(-.14,.14),(-.23,.1)],bev=.012)
        both(lambda s:(plan([(.235,.012),(.21,.078),(.12,.176),(.06,.186),(.09,.1),(.15,.012)],.29,.365,'team',mirror=False,top=[(.2,.012),(.17,.07),(.1,.145),(.05,.155),(.08,.09),(.13,.012)],bev=.006) if s>0 else plan([(x,-y) for x,y in [(.235,.012),(.21,.078),(.12,.176),(.06,.186),(.09,.1),(.15,.012)]],.29,.365,'team',mirror=False,top=[(x,-y) for x,y in [(.2,.012),(.17,.07),(.1,.145),(.05,.155),(.08,.09),(.13,.012)]],bev=.006),
          smoke(-.02,s*.17,.33,s),crate(-.2,s*.1,.385,.1,.07,.035,'b2')))
        hatch(-.05,.065,.385,.05);hatch(-.05,-.07,.385,.042,'b');peri(.03,.065,.385);peri(.02,-.09,.385,.036)
        box(-.27,0,.3,.05,.24,.06,'b2',.006);roll(-.275,0,.355,.2,.02);ant(-.19,.13,.38);ant(-.2,-.12,.38,.24)
        box(-.13,0,.387,.09,.12,.012,'team',.004)
        T_(B);box(.2,0,.3,.09,.1,.07,'b2',.012);barrel(.2,0,.335,.47,.02);tube([(-.05,-.07,.42),(.08,-.07,.43)],.008);box(-.06,-.07,.415,.05,.02,.02,'gun',.002)
    else:
        tankhullG();T_(T);cyl(-.03,0,.262,.14,.03,'z','gun',24)
        plan([(.26,.03),(.06,.16),(-.17,.175),(-.3,.1)],.285,.39,'b',top=[(.1,.025),(.0,.09),(-.16,.11),(-.24,.07)],bev=.008)
        both(lambda s:(prof([(.12,.3),(-.12,.31),(-.3,.36),(-.33,.42),(-.16,.375),(.02,.36)],s*.165,s*.19,'team',.004),spikes([(-.31,s*.12,.36,-70)],.09,.018),box(-.08,s*.115,.372,.17,.05,.014,'team',.003,(s*-28,0,0))))
        hatch(-.12,0,.39,.055);grille(-.215,0,.383,.05,.1,4,glow='hot');ant(-.2,.08,.38,.28);peri(.0,.0,.382,.04)
        T_(B);both(lambda s:barrel(.12,s*.042,.335,.52,.0165,brake=2,sleeve=False));box(.15,0,.3,.12,.15,.07,'b2',.01)
    return dict(piv=(-.03,0),s=1.0)
@unit
def heavy(T,B):
    if not G():
        tankhullA(1.08,.7,.215,.16);both(lambda s:(crate(-.12,s*.31,.266,.2,.09,.05,'b2'),box(.33,s*.27,.262,.2,.08,.05,'team',.01,(0,8,0))));T_(T)
        cyl(-.02,0,.262,.2,.035,'z','gun',28)
        plan([(.27,.1),(.2,.215),(-.16,.245),(-.34,.17)],.29,.45,'b',top=[(.17,.08),(.11,.155),(-.17,.18),(-.3,.13)],bev=.016)
        both(lambda s:(box(.02,s*.225,.315,.26,.035,.11,'team',.01,(s*-22,0,0)),box(-.18,s*.232,.315,.11,.03,.1,'b2',.008,(s*-20,0,0)),smoke(.14,s*.2,.4,s,4)))
        hatch(-.03,.09,.45,.06);box(-.05,-.09,.45,.12,.1,.05,'b2',.01);cyl(.0,-.09,.475,.03,.05,'x','glass',12)
        box(-.36,0,.31,.08,.3,.09,'b2',.008);roll(-.37,0,.4,.26,.024);ant(-.26,.16,.45,.36);ant(-.27,-.15,.45,.28);box(-.18,0,.452,.12,.2,.012,'team',.004)
        T_(B);both(lambda s:(barrel(.22,s*.075,.365,.5,.024),));box(.24,0,.315,.12,.25,.1,'b2',.016)
    else:
        L=1.1;tankhullG(L,.7,.23,.165);both(lambda s:(prof([(.62,.1),(.5,.24),(.3,.27),(.34,.12)],s*.05,s*.2,'b2',.006),box(.42,s*.125,.262,.1,.05,.008,'team',.002,(0,14,0)),spikes([(.56,s*.12,.2,75)],.1,.02)));T_(T)
        cyl(-.05,0,.28,.2,.035,'z','gun',28);plan([(.24,.08),(.1,.24),(-.22,.25),(-.38,.14)],.31,.46,'b',top=[(.08,.05),(.02,.14),(-.2,.16),(-.31,.1)],bev=.012)
        both(lambda s:(prof([(.12,.33),(-.2,.34),(-.42,.42),(-.44,.52),(-.22,.43),(.02,.42)],s*.24,s*.27,'team',.005),spikes([(-.38,s*.18,.42,-60),(-.3,s*.2,.44,-45)],.12,.02),cyl(-.3,s*.08,.4,.03,.14,'z','rust',12)))
        hatch(-.06,.0,.46,.065);grille(-.2,0,.452,.08,.16,5,glow='hot');ant(-.2,.14,.44,.34)
        T_(B);barrel(.12,0,.385,.68,.034,brake=2,sleeve=False);box(.17,0,.32,.16,.22,.11,'b2',.014);both(lambda s:barrel(.14,s*.125,.36,.3,.012,brake=0,sleeve=False))
    return dict(piv=(-.03,0),s=1.0)
# ================================================================ Radfahrzeuge
def cab(x,w,z,h,L=.2,m='b'):
    """Fahrerkabine: schräge Front, dunkle Scheiben"""
    a=w/2;prof([(x-L/2,z),(x+L/2,z),(x+L/2+.02,z+h*.35),(x+L*.28,z+h),(x-L/2,z+h)],-a,a,m,.012)
    prof([(x+L/2+.024,z+h*.4),(x+L*.3,z+h*.92),(x+L*.27,z+h*.92),(x+L/2-.02,z+h*.4)],-a*.86,a*.86,'glass',.002)
    both(lambda s:prof([(x-L*.3,z+h*.45),(x+L*.3,z+h*.45),(x+L*.16,z+h*.86),(x-L*.3,z+h*.86)],s*a-.004,s*a+.004,'glass',0))
    prof([(x+L/2+.027,z+h*.36),(x+L*.3+.004,z+h*.94),(x+L*.27,z+h*.94),(x+L/2-.02,z+h*.36)],-.009,.009,m,.002);prof([(x+L*.28,z+h*.98),(x+L*.44,z+h*.93),(x+L*.44,z+h*.96),(x+L*.28,z+h*1.02)],-a*.92,a*.92,'b2',.003)
    box(x+L/2+.03,0,z+h*.02,.03,w*.92,h*.16,'b2',.006);both(lambda s:tube([(x+L/2+.026,s*a*.2,z+h*.42),(x+L*.4,s*a*.55,z+h*.7)],.003,'dark',1))
    both(lambda s:(box(x+L*.42,s*(a+.03),z+h*.5,.015,.03,.05,'gun',.003),lamp(x+L/2+.018,s*a*.75,z+h*.2,.017)))
def frame(x0,x1,w,z,h=.05):box((x0+x1)/2,0,z,x1-x0,w,h,'gun',.006)
def wheels(X,W,r,w):both(lambda s:[wheel(x,s*(W/2-w/2),r,w) for x in X])
def guard(X,W,r,w,m='b'):
    """Radkästen als Trapezbögen"""
    both(lambda s:[prof([(x-r*1.35,r*1.0),(x-r*.85,r*2.02),(x-r*.85,r*2.14),(x+r*.85,r*2.14),(x+r*.85,r*2.02),(x+r*1.35,r*1.0),(x+r*1.45,r*1.0),(x+r*.92,r*2.24),(x-r*.92,r*2.24),(x-r*1.45,r*1.0)],s*(W/2-w-.01),s*(W/2+.012),m,.004) for x in X])
@unit
def scout(T,B):
    if not G():   # kantiger Spähwagen 4x4 mit Kuppelturm
        W=.56;wheels([-.3,.3],W,.115,.1);guard([-.3,.3],W,.115,.1);a=W/2-.05
        loft([(-.5,[(a-.08,.12),(a-.02,.2),(a-.04,.31),(a-.1,.33)]),(-.2,[(a-.06,.09),(a,.2),(a-.05,.34),(a-.1,.36)]),(.12,[(a-.06,.09),(a,.2),(a-.06,.34),(a-.1,.355)]),(.3,[(a-.06,.09),(a-.02,.2),(a-.06,.26),(a-.1,.27)]),(.5,[(a-.1,.12),(a-.06,.18),(a-.1,.21),(a-.13,.215)])],'b',.012)
        box(.215,0,.272,.012,.28,.07,'glass',.003,(0,-62,0));both(lambda s:(box(.06,s*(a-.022),.255,.12,.01,.05,'glass',.002,(s*-20,0,0)),box(-.1,s*(a-.0),.17,.2,.02,.1,'team',.004),lamp(.49,s*.13,.19,.018),box(-.5,s*.14,.2,.03,.08,.12,'b2',.006)))
        box(.4,0,.236,.14,.2,.012,'team',.004,(0,15,0));wheel(-.53,0,.0,.001) if False else cyl(-.53,0,.235,.085,.06,'x','rub',20,cx=True);cyl(-.56,0,.235,.045,.012,'x','b2',12,cx=True);roll(-.33,0,.335,.26,.028);ant(-.42,.18,.32,.36)
        T_(T);cyl(-.04,0,.352,.1,.02,'z','gun',20);plan([(.09,.04),(.04,.1),(-.08,.1),(-.13,.05)],.37,.44,'b',top=.72);both(lambda s:box(-.02,s*.09,.385,.12,.02,.05,'team',.004,(s*-14,0,0)));cyl(-.06,0,.44,.02,.05,'z','gun',12);box(-.06,0,.48,.04,.09,.035,'b2',.006)
        T_(B);box(.09,0,.385,.07,.05,.045,'gun',.006);both(lambda s:cyl(.1,s*.014,.408,.009,.22,'x','gun',10))
    else:         # Buggy: Rohrrahmen, Stachelfront, offener MG-Kranz
        W=.58;wheels([.33],W,.1,.08);wheels([-.3],W,.135,.12);a=.15
        loft([(-.42,[(a,.12),(a,.2),(a-.02,.25),(a-.05,.26)]),(.05,[(a+.02,.08),(a+.02,.15),(a,.22),(a-.04,.23)]),(.3,[(a-.04,.09),(a-.03,.14),(a-.05,.19),(a-.08,.2)]),(.55,[(.02,.13),(.03,.14),(.03,.15),(.02,.155)])],'b',.01)
        both(lambda s:(tube([(.22,s*.13,.2),(.04,s*.16,.4),(-.24,s*.16,.42),(-.42,s*.12,.24)],.014,'rust'),tube([(.04,s*.16,.4),(-.0,s*.16,.2)],.012,'rust'),tube([(.32,0,.12),(.33,s*.24,.1)],.014,'gun'),tube([(-.3,0,.16),(-.3,s*.24,.135)],.018,'gun'),
          prof([(-.44,.27),(-.16,.29),(-.12,.31),(-.46,.33)],s*.17,s*.29,'team',.005),prof([(.22,.215),(.44,.215),(.42,.235),(.22,.235)],s*.2,s*.29,'team',.004),tube([(-.36,s*.07,.24),(-.5,s*.07,.33)],.02,'rust'),spikes([(.5,s*.05,.13,85),(.45,s*.12,.12,80)],.09,.014),lamp(.36,s*.09,.21,.02,'amb')))
        tube([(.04,.16,.4),(.04,-.16,.4)],.012,'rust');tube([(-.24,.16,.42),(-.24,-.16,.42)],.012,'rust');box(.04,0,.15,.12,.2,.05,'dark');grille(-.33,0,.262,.12,.16,5,glow='hot');box(.16,0,.21,.1,.2,.01,'b2',.003,(0,14,0));ant(-.36,.12,.25,.4)
        T_(T);cyl(-.1,0,.425,.085,.018,'z','b2',18);cyl(-.1,0,.44,.03,.04,'z','gun',12);both(lambda s:prof([(-.08,.45),(.04,.46),(.0,.55),(-.09,.53)],s*.055,s*.075,'team',.003))
        T_(B);box(-.07,0,.47,.12,.05,.05,'gun',.006);cyl(-.01,0,.495,.03,.05,'x','gun',12);[cyl(.0,math.cos(k*2.094)*.016,.495+math.sin(k*2.094)*.016,.009,.24,'x','steel',8) for k in range(3)];box(-.08,.06,.46,.07,.05,.06,'rust',.005)
    return dict(piv=(-.04,0) if not G() else(-.1,0),s=.92)
@unit
def bike(T,B):
    r=.13
    if not G():
        wheel(-.28,0,r,.1);wheel(.3,.0,r,.08);loft([(-.42,[(.05,.22),(.08,.27),(.06,.32),(.03,.33)]),(-.1,[(.07,.1),(.1,.2),(.09,.29),(.05,.31)]),(.14,[(.07,.12),(.1,.24),(.08,.34),(.04,.36)]),(.36,[(.03,.25),(.05,.28),(.04,.31),(.02,.32)])],'b',.01)
        both(lambda s:(box(.05,s*.105,.2,.24,.014,.09,'team',.004,(0,-12,0)),tube([(.18,s*.05,.33),(.3,s*.055,.13)],.012,'steel')));lamp(.35,0,.3,.026);box(.22,0,.35,.012,.13,.09,'glass',.003,(0,-35,0))
    else:
        both(lambda s:wheel(-.28,s*.15,.14,.1));wheel(.32,0,.12,.09);loft([(-.42,[(.08,.18),(.11,.24),(.08,.3),(.04,.31)]),(-.05,[(.07,.1),(.09,.18),(.08,.26),(.05,.28)]),(.2,[(.05,.18),(.07,.24),(.05,.33),(.03,.34)]),(.45,[(.015,.3),(.02,.31),(.02,.32),(.01,.33)])],'b',.008)
        both(lambda s:(tube([(.15,s*.05,.3),(.32,s*.06,.12)],.014,'rust'),prof([(-.42,.31),(-.16,.3),(-.14,.32),(-.46,.38)],s*.09,s*.22,'team',.004),prof([(.06,.2),(.24,.27),(.22,.33),(.04,.28)],s*.075,s*.09,'team',.003),tube([(-.2,s*.09,.16),(-.5,s*.1,.26)],.02,'rust'),spikes([(.44,s*.03,.29,70)],.08,.012)));lamp(.38,0,.33,.02,'amb')
    # Fahrer + Raketenrohre
    ball(-.05,0,.44,.055,'b2',(1,1,1.1),14);box(-.09,0,.32,.09,.13,.12,'canv',.02,(0,18,0));both(lambda s:(tube([(-.06,s*.06,.41),(.05,s*.1,.37),(.16,s*.08,.39)],.02,'canv'),tube([(-.1,s*.05,.32),(.04,s*.1,.28),(-.02,s*.09,.17)],.028,'canv'),pod(-.1,s*.19,.34,1,1,.036,.36,'b2','red',el=6)))
    tube([(.16,.1,.39),(.16,-.1,.39)],.009,'gun');box(-.02,0,.43,.03,.06,.03,'glass',.004);return dict(s=.92)
@unit
def harv(T,B):
    """Kristallsammler: gepanzerter Schwerlaster mit hohler Mulde; die Ladung ist ein eigenes Blatt (5 Füllstufen)"""
    g=G();W=.62;wheels([-.42,-.18,.42],W,.125,.12);frame(-.58,.56,.3,.13,.06);x0,x1,fl=-.62,.2,.3
    if not g:
        cab(.42,.46,.2,.3,.26);box(.44,0,.505,.13,.3,.018,'b2',.005);box(.44,0,.52,.035,.28,.006,'team',.002);guard([.42],W,.125,.12);both(lambda s:cyl(.38,s*.19,.505,.016,.025,'z','amb',12))
        both(lambda s:(prof([(x0,.24),(x1,.22),(x1,.52),(x0,.52)],s*.255,s*.295,'b',.008),[box(-.55+i*.23,s*.302,.27,.03,.025,.25,'b2',.004) for i in range(4)],box(-.205,s*.303,.36,.4,.012,.11,'team',.003),box(-.21,s*.275,.515,.86,.055,.025,'b2',.006)))
        [box(q,0,.24,.04,.52,.28,'b',.008) for q in(x0,x1)];[box(q,0,.515,.05,.6,.025,'b2',.006) for q in(x0,x1)];box(x0-.025,0,.3,.012,.34,.12,'team',.004);both(lambda s:box(x0-.03,s*.2,.28,.02,.03,.2,'b2',.004))
        prof([(.56,.1),(.68,.05),(.72,.09),(.62,.22)],-.24,.24,'b2',.01);[tube([(.6,y,.16),(.78,y,.05)],.016,'steel') for y in(-.18,-.06,.06,.18)];cyl(.76,0,.075,.04,.46,'y','gun',14,cx=True)
    else:
        prof([(.24,.18),(.6,.16),(.7,.22),(.5,.44),(.24,.46)],-.22,.22,'b',.012);prof([(.69,.245),(.52,.425),(.5,.425),(.66,.24)],-.18,.18,'glass',.002);both(lambda s:(prof([(.28,.3),(.56,.24),(.5,.36),(.28,.4)],s*.22,s*.235,'team',.003),lamp(.67,s*.17,.2,.02,'amb'),tube([(.2,s*.24,.2),(.2,s*.25,.6)],.026,'rust'),cyl(.2,s*.25,.6,.03,.03,'z','gun',12)))
        both(lambda s:(prof([(x0-.03,.24),(x1-.06,.22),(x1-.06,.55),(x0-.03,.49)],s*.265,s*.3,'b',.008),[prof([(-.6+i*.24,.26),(-.54+i*.24,.26),(-.55+i*.24,.54+i*.02),(-.59+i*.24,.54+i*.02)],s*.295,s*.33,'b2',.004) for i in range(3)],prof([(-.52,.36),(.02,.36),(.02,.47),(-.52,.44)],s*.3,s*.315,'team',.003)))
        box(x1-.06,0,.22,.04,.54,.33,'b',.008);box(x0-.03,0,.24,.04,.54,.25,'b',.008);box(x0-.055,0,.3,.012,.3,.1,'team',.004);guard([.42],W,.125,.12,'b2')
        both(lambda s:prof([(.6,.1),(.86,.03),(.88,.06),(.66,.2)],s*.04,s*.26,'gun',.005));[cyl(.8,y,.05,.02,.12,Matrix.Rotation(math.radians(95),4,'Y'),'steel',8,r2=.002) for y in(-.22,-.11,0,.11,.22)];grille(.32,0,.462,.12,.24,5,glow='hot');x1-=.06;x0-=.03
    box((x0+x1)/2,0,fl-.05,x1-x0,.52,.05,'dark',0);[box(x0+.1+i*.14,0,fl,.02,.5,.012,'gun',.002) for i in range(5)]
    C=[]
    for lv in range(1,6):
        A=[];group(A);rn=random.Random(7);top=.075*lv;cx=(x0+x1)/2;hx=(x1-x0)/2-.024;hy=.242;NX,NY=23,14
        def hz(x,y):d=((x-cx)/hx)**2*.55+(y/hy)**2*.45;return fl+top*(1-.55*min(1,d))-.012
        v=[];f=[]
        for i in range(NX+1):
            for j in range(NY+1):x=cx+hx*(2*i/NX-1);y=hy*(2*j/NY-1);v.append((x,y,hz(x,y)-.012))
        for i in range(NX):
            for j in range(NY):q=i*(NY+1)+j;f.append((q,q+NY+1,q+NY+2,q+1))
        mesh(v,f,'crG',0)
        KX,KY=11,7
        for i in range(KX):
            for j in range(KY):
                x=cx+hx*.93*(2*(i+rn.random())/KX-1);y=hy*.88*(2*(j+rn.random())/KY-1);r=rn.uniform(.03,.058);h=rn.uniform(.07,.15)*(1+.12*lv);o=cyl(0,0,-.02,r,h,'z','crG' if rn.random()<.5 else 'crB',rn.choice((4,5,6)),r2=r*.12,bev=0)
                for p in o.data.polygons:p.use_smooth=False
                o.data.transform(Matrix.Translation((x,y,hz(x,y)))@eul(rn.uniform(-.8,.8),rn.uniform(-.8,.8),rn.uniform(0,6)))
        C.append(A)
    return dict(s=1.05,cargo=C)
@unit
def mcv(T,B):
    """Baufahrzeug: riesiger Achtachser mit Kran und gefaltetem Gebäudemodul"""
    g=G();W=.66;wheels([-.52,-.3,.18,.42],W,.12,.12);frame(-.7,.58,.34,.14,.07)
    if not g:cab(.5,.5,.22,.26,.24);box(.5,0,.485,.14,.34,.02,'team',.005);guard([.42],W,.12,.12)
    else:prof([(.36,.18),(.66,.14),(.76,.2),(.6,.42),(.36,.44)],-.24,.24,'b',.012);prof([(.745,.225),(.61,.405),(.59,.405),(.715,.22)],-.2,.2,'glass',.002);both(lambda s:(prof([(.4,.28),(.64,.22),(.58,.34),(.4,.38)],s*.24,s*.255,'team',.003),lamp(.73,s*.18,.19,.02,'amb')))
    plan([(.32,.26),(.26,.32),(-.66,.32),(-.72,.26)],.24,.46,'b',top=.94,bev=.014)
    both(lambda s:([box(-.56+i*.2,s*.318,.27,.025,.03,.18,'b2',.004) for i in range(5)],[box(-.46+i*.2,s*.318,.3,.14,.012,.1,'team' if i in(1,2) else 'b2',.003) for i in range(4)],box(-.2,s*.33,.22,.9,.03,.03,'b2',.004)))
    plan([(.2,.2),(.14,.24),(-.3,.24),(-.36,.2)],.455,.53,'b2',top=.9);grille(-.08,0,.532,.24,.3,8,glow='hot' if g else None);box(-.52,.0,.455,.2,.4,.03,'team',.006);cyl(-.52,0,.485,.075,.03,'z','gun',20)
    # Kran, zusammengelegt
    P=[(-.52,0,.52),(.12,0,.62)]
    for y in(-.035,.035):tube([(-.52,y,.53),(.24,y,.6)],.012,'crane');tube([(-.52,y,.6),(.24,y,.65)],.01,'crane')
    for i in range(9):x=-.5+i*.09;tube([(x,-.035,.532+(x+.5)*.09),(x+.045,-.035,.6+(x+.5)*.07),(x+.09,-.035,.54+(x+.5)*.09)],.006,'crane');tube([(x,.035,.532+(x+.5)*.09),(x+.045,.035,.6+(x+.5)*.07),(x+.09,.035,.54+(x+.5)*.09)],.006,'crane')
    box(-.6,0,.5,.12,.14,.1,'crane',.01);cyl(.24,0,.62,.03,.09,'y','gun',12,cx=True);both(lambda s:(cyl(.2,s*.2,.46,.03,.1,'z','rust' if g else 'steel',12),box(-.66,s*.24,.46,.05,.05,.03,'amb',.004)));ant(-.68,.26,.46,.3)
    return dict(s=1.12)
def truckbase(W=.54,L=1.0,X=(-.36,-.14,.34),r=.11,cl=.22):
    wheels(list(X),W,r,.105);frame(-L/2,L/2-.05,.26,.12,.06)
    if not G():cab(L/2-.12,W-.08,.18,.26,cl);box(L/2-.13,0,.445,.1,.26,.018,'team',.005);guard([X[-1]],W,r,.105)
    else:
        x=L/2-.12;prof([(x-.13,.16),(x+.14,.13),(x+.22,.18),(x+.08,.38),(x-.13,.4)],-W/2+.05,W/2-.05,'b',.012);prof([(x+.208,.2),(x+.09,.365),(x+.07,.365),(x+.18,.195)],-W/2+.09,W/2-.09,'glass',.002)
        both(lambda s:(prof([(x-.1,.25),(x+.11,.2),(x+.05,.31),(x-.1,.35)],s*(W/2-.05),s*(W/2-.035),'team',.003),lamp(x+.2,s*(W/2-.1),.175,.018,'amb'),tube([(x-.16,s*(W/2-.05),.2),(x-.16,s*(W/2-.05),.5)],.02,'rust')))
        spikes([(x+.2,s*.1,.13,85) for s in(-1,1)],.07,.014)
@unit
def mlrs(T,B):
    truckbase();box(-.2,0,.18,.56,.46,.06,'b',.01);both(lambda s:(box(-.2,s*.235,.13,.5,.02,.1,'b2' ,.004),crate(.04,s*.16,.24,.09,.1,.06,'b2')))
    T_(T);cyl(-.24,0,.24,.15,.03,'z','gun',24);box(-.26,0,.27,.2,.24,.06,'b2',.008)
    if not G():
        both(lambda s:pod(-.2,s*.12,.44,3,2,.036,.46,'b','red',el=14));box(-.26,0,.52,.3,.05,.04,'team',.006,(0,-14,0));both(lambda s:box(-.2,s*.222,.4,.26,.014,.09,'team',.003,(0,-14,0)))
    else:
        pod(-.2,0,.44,2,4,.045,.5,'b','red',el=20);both(lambda s:(prof([(-.44,.28),(.02,.44),(.06,.6),(-.36,.46)],s*.235,s*.26,'team',.004),spikes([(-.4,s*.24,.42,-50)],.1,.018)))
    return dict(piv=(-.24,0),s=1.0)
@unit
def arty(T,B):
    """Haubitze: fährt mit flachem Rohr, stellt sich mit Sporn, Stützen und steilem Rohr auf (6 Stufen)"""
    H=kit.CUR;n=6
    def f(i):
        t=i/(n-1);el=5+t*38;sp=-8+t*62
        if not G():
            tankhullA(.94,.54,.18,.12);box(-.02,0,.252,.4,.36,.02,'gun',.004);xf(lambda:(plan([(.1,.15),(.02,.22),(-.3,.22),(-.36,.16)],0,.17,'b',top=.84,bev=.014),both(lambda s:box(-.13,s*.205,.03,.24,.02,.1,'team',.005,(s*-10,0,0))),hatch(-.18,.07,.17,.05),peri(-.06,-.08,.17),box(-.22,-.07,.172,.12,.1,.012,'team',.003),ant(-.3,.14,.17)),Matrix.Translation((.02-t*.08,0,.262)))
            box(.06-t*.08,0,.3,.16,.13,.11,'b2',.014);barrel(.08-t*.08,0,.365,.8,.025,brake=2,el=el)
        else:
            tankhullG(.94,.52,.19,.115);both(lambda s:xf(lambda:(prof([(.28,0),(-.18,.01),(-.28,.16),(-.1,.16),(.22,.1)],-.015,.015,'team',.005),spikes([(-.22,0,.14,-60)],.1,.018)),Matrix.Translation((-.2,s*(.2+t*.05),.26))@Matrix.Rotation(math.radians(-s*t*34),4,'X')));box(-.12,0,.27,.36,.24,.1,'b',.014);box(-.02,0,.34,.2,.14,.12,'b2',.014)
            barrel(-.04,0,.41,.86,.03,brake=2,el=el,sleeve=False);R=Matrix.Translation((-.02,0,.44))@Matrix.Rotation(-math.radians(el),4,'Y')@Matrix.Rotation(math.pi/2,4,'Y')
            for s in(-1,1):o=cyl(0,s*.05,0,.014,.34,'z','steel',10);o.data.transform(R)
            cyl(-.3,0,.36,.05,.1,'z','rust',14)
        # Erdsporn am Heck klappt aus, Stützfüße fahren seitlich heraus
        xf(lambda:(prof([(0,-.02),(-.2,-.03),(-.27,.0),(-.2,.02),(0,.03)],-.19,.19,'b2',.006),both(lambda s:prof([(0,-.04),(-.24,-.05),(-.24,.04),(0,.05)],s*.19,s*.205,'team',.004))),Matrix.Translation((-.46,0,.15))@Matrix.Rotation(math.radians(80-t*112),4,'Y') if 0 else Matrix.Translation((-.46,0,.15))@Matrix.Rotation(math.radians(70-t*105),4,'Y'))
        both(lambda s:[(tube([(x,s*.2,.2),(x,s*(.27+t*.13),.16)],.022,'steel'),cyl(x,s*(.27+t*.13),.16-t*.14,.02,.05+t*.14,'z','steel',12),cyl(x,s*(.27+t*.13),.13-t*.13,.05,.022,'z','b2',14)) for x in(.3,-.34)] if t>0 else None)
    return dict(s=1.0,anim=kit.states(H,n,f),na=n,dp=[0,n])
@unit
def bm(T,B):
    """Fernrakete: Startschiene richtet die Rakete senkrecht auf (7 Stufen)"""
    H=kit.CUR;n=7
    def f(i):
        t=i/(n-1);t=t*t*(3-2*t);g=G();truckbase(.56,1.16,(-.46,-.24,-.02,.44),.105);box(-.2,0,.18,.72,.44,.05,'b',.01);both(lambda s:(box(-.2,s*.225,.13,.62,.02,.09,'b2',.004),box(-.36,s*.2,.23,.2,.05,.05,'team',.005)))
        def roc():
            box(.42,0,.0,.86,.09,.04,'gun',.006);[box(q,0,.02,.05,.2,.05,'b2',.006) for q in(.1,.45,.78)]
            if t<.9:[tube([(q,math.cos(a*.314)*.088,.125+math.sin(a*.314)*.088) for a in range(0,11)],.01,'b2') for q in(.45,.78)]
            cyl(.02,0,.125,.078,.72,'x','canv' if not g else 'G2',24);cyl(.74,0,.125,.078,.24,'x','gun',24,r2=.008);cyl(.6,0,.125,.081,.09,'x','team',24);cyl(.4,0,.125,.0795,.012,'x','dark',24);cyl(.12,0,.125,.081,.03,'x','dark',24);cyl(-.02,0,.125,.05,.05,'x','dark',18,r2=.06)
            for k in range(4):
                a=k*math.pi/2+math.pi/4;o=prof([(.0,.07),(.18,.07),(.06,.16),(.0,.16)],-.006,.006,'gun',.002);o.data.transform(Matrix.Translation((0,0,.125))@Matrix.Rotation(a,4,'X'))
        a=math.radians(9+t*81);xf(roc,Matrix.Translation((-.56-t*.02,0,.27))@Matrix.Rotation(-a,4,'Y'));tube([(-.22,0,.22),(-.56+math.cos(a)*.4,0,.27+math.sin(a)*.4)],.022,'steel');tube([(-.22,0,.22),(-.56+math.cos(a)*.2-.1*t,0,.25+math.sin(a)*.2)],.03,'gun')
        both(lambda s:[(tube([(x,s*.2,.17),(x,s*(.27+t*.1),.15)],.02,'steel'),cyl(x,s*(.27+t*.1),.15-t*.13,.018,.05+t*.13,'z','steel',12),cyl(x,s*(.27+t*.1),.12-t*.12,.05,.02,'z','b2',14)) for x in(.2,-.58)])
    return dict(s=1.1,anim=kit.states(H,n,f),na=n,dp=[0,n])
@unit
def minel(T,B):
    truckbase();plan([(.12,.2),(.08,.24),(-.44,.24),(-.48,.2)],.18,.36,'b',top=.92);both(lambda s:(box(-.2,s*.235,.22,.3,.014,.09,'team',.003),))
    for i in range(3):
        for s in(-1,1):cyl(-.02-i*.15,s*.1,.36,.058,.035,'z','b2',18);cyl(-.02-i*.15,s*.1,.395,.03,.015,'z','red',12)
    box(-.18,0,.36,.44,.02,.06,'team',.003);prof([(-.46,.3),(-.62,.08),(-.65,.1),(-.5,.33)],-.1,.1,'steel',.004);both(lambda s:prof([(-.44,.34),(-.62,.08),(-.65,.1),(-.48,.38)],s*.1,s*.125,'b2',.004));cyl(-.6,0,.1,.05,.03,'z','b2',16);return dict(s=.98)
@unit
def mech(T,B):
    """Bergepanzer: Kranarm, Räumschild, Werkzeugkisten"""
    if not G():tankhullA(.92,.54,.18,.12)
    else:tankhullG(.92,.54,.19,.12)
    plan([(.26,.12),(.18,.18),(-.02,.18),(-.06,.14)],.25,.37,'b',top=.8);box(.17,0,.29,.012,.22,.05,'glass',.003,(0,-35,0));box(.06,0,.372,.1,.14,.012,'team',.003);both(lambda s:(crate(-.24,s*.2,.25,.2,.09,.07,'team'),))
    cyl(-.16,0,.26,.09,.05,'z','gun',20);box(-.16,0,.3,.12,.14,.1,'crane',.012)
    def arm():
        for s in(-1,1):box(.26,s*.035,-.02,.56,.022,.05,'crane',.005)
        [box(q,0,-.012,.02,.07,.035,'crane',.003) for q in(.1,.24,.38,.5)];cyl(.54,0,.0,.03,.08,'y','gun',12,cx=True)
    xf(arm,Matrix.Translation((-.16,0,.38))@Matrix.Rotation(math.pi,4,'Z')@Matrix.Rotation(-math.radians(24),4,'Y'));tube([(-.65,0,.6),(-.65,0,.36)],.005,'steel');box(-.65,0,.3,.03,.03,.06,'steel',.006);tube([(-.2,0,.34),(-.42,0,.46)],.018,'steel')
    prof([(.5,.04),(.56,.02),(.59,.1),(.55,.24),(.53,.24),(.56,.1)],-.3,.3,'b2',.006);box(.583,0,.05,.012,.5,.05,'team',.003);both(lambda s:tube([(.36,s*.16,.14),(.55,s*.16,.12)],.018,'gun'));return dict(s=1.0)
@unit
def blay(T,B):
    if not G():tankhullA(1.0,.56,.19,.125)
    else:tankhullG(1.0,.56,.2,.125)
    for s in(-1,1):
        for z,x in((.3,-.02),(.375,-.06)):
            prof([(-.5+x,z),(.52+x,z),(.6+x,z+.03),(.52+x,z+.055),(-.5+x,z+.055),(-.58+x,z+.03)],s*.07,s*.25,'steel',.005)
            [box(-.42+x+i*.12,s*.16,z+.055,.03,.17,.006,'b2',.001) for i in range(8)]
            box(x,s*.255,z+.012,.9,.012,.03,'team',.002)
    cyl(-.05,0,.29,.03,.14,'z','steel',12);both(lambda s:box(0,s*.0,.36,.3,.1,.05,'team',.006) if s>0 else None);tube([(.3,0,.24),(.5,0,.33)],.022,'steel');lamp(.46,.0,.24,.02,'amb');return dict(s=1.06)
@unit
def aa(T,B):
    """Flakpanzer (Azur): Vierlingsraketen + Suchradar"""
    tankhullA(.94,.54,.18,.12);cyl(-.05,0,.252,.13,.03,'z','gun',24);plan([(.12,.07),(.06,.12),(-.18,.12),(-.24,.08)],.275,.4,'b',top=.82);both(lambda s:(pod(-.02,s*.19,.4,2,2,.03,.32,'b','white',el=18),box(-.02,s*.262,.37,.18,.012,.07,'team',.003,(0,-18,0))));box(.06,0,.4,.05,.1,.05,'b2',.008);cyl(.085,0,.425,.022,.015,'x','glass',14)
    cyl(-.17,0,.4,.018,.1,'z','gun',12);xf(lambda:(prof([(-.02,-.05),(.02,-.05),(.035,.05),(-.005,.05)],-.15,.15,'team',.006),[box(.03,-.12+i*.06,-.04,.006,.012,.08,'steel',0) for i in range(5)]),Matrix.Translation((-.17,0,.53))@Matrix.Rotation(math.radians(35),4,'Z'));return dict(s=.98)
STY.update(aa='A',stank='A',walk='A',hovt='A',jugg='A',mgen='G',demo='G',tunnel='G',spider='G')
@unit
def stank(T,B):
    """Tarnpanzer: facettierte, fast lichtschluckende Flunder"""
    L,W=1.0,.6;both(lambda s:track(s*(W/2-.075),-.44,.4,.11,.15,6))
    P=[(.56,.0),(.42,.2),(.1,.31),(-.4,.31),(-.52,.2)]
    plan(P,.13,.2,'st',top=[(.56,0),(.42,.21),(.1,.33),(-.4,.33),(-.52,.22)],bev=.004);plan([(.56,0),(.42,.21),(.1,.33),(-.4,.33),(-.52,.22)],.2,.36,'st',top=[(.14,0),(.12,.05),(.02,.1),(-.26,.1),(-.34,.06)],bev=.004)
    both(lambda s:(box(-.13,s*.245,.255,.3,.045,.012,'team',.003,(s*-35,0,0)),pod(-.12,s*.13,.355,1,2,.026,.24,'st','red',el=6)));box(.27,0,.272,.12,.1,.01,'amb',.002,(0,21,0)) if 0 else box(.2,0,.315,.05,.12,.02,'glass',.003,(0,21,0));grille(-.42,0,.285,.1,.2,5);return dict(s=1.0)
DEF['soil']=dict(col=(.15,.095,.055),rough=1,wear=0,dust=0,var=.35);DEF['soil2']=dict(col=(.05,.032,.02),rough=1,wear=0,dust=0,var=.3)
DEF['st']=dict(col=(.085,.088,.083),rough=.35,metal=.2,wear=.45,edge=(.45,.45,.43),dust=.35)
@unit
def mgen(T,B):
    """Schleierwagen: Störsender-Lkw; Teleskopmast fährt hoch, vier Flächenantennen klappen auf (6 Stufen)"""
    H=kit.CUR;n=6
    def f(i):
        t=i/(n-1);truckbase(.56,1.08,(-.42,-.18,.38));box(-.2,0,.18,.74,.5,.03,'b2',.006)
        # Aggregatkoffer mit Lüftern, Türen, Kabeltrommel
        box(.06,0,.21,.17,.46,.2,'b',.012);both(lambda s:(grille(.06,s*.1,.412,.11,.12,6),box(.06,s*.232,.24,.12,.012,.13,'b2',.003),box(.06,s*.24,.3,.02,.012,.02,'steel',0)));tube([(.0,.17,.41),(.0,.17,.5),(-.03,.17,.52)],.016,'gun')
        box(-.5,0,.21,.12,.46,.14,'b',.012);both(lambda s:(cyl(-.5,s*.14,.4,.045,.09,'y','gun',16,cx=True),cyl(-.5,s*.14,.4,.053,.014,'y','b2',16,cx=True),box(-.2,s*.243,.2,.32,.014,.055,'team',.003),box(-.5,s*.233,.235,.08,.01,.08,'team',.002)))
        cx=-.23;box(cx,0,.21,.2,.24,.08,'b2',.01);z0=.29;hs=.12+t*.17;w=.052
        for k in range(3):   # Gittermast, drei Schüsse
            z=z0+k*(.02+t*.15);q=w-k*.011
            for sx in(-1,1):
                for sy in(-1,1):tube([(cx+sx*q,sy*q,z),(cx+sx*q,sy*q,z+hs)],.0065,'steel',1)
            for j in range(4):
                za=z+hs*j/4;zb=z+hs*(j+1)/4
                for sx,sy,ex,ey in((-1,-1,1,-1),(1,-1,1,1),(1,1,-1,1),(-1,1,-1,-1)):tube([(cx+sx*q,sy*q,za),(cx+ex*q,ey*q,zb)],.0035,'gun',1)
            box(cx,0,z+hs-.008,2*q+.02,2*q+.02,.014,'gun',.002)
        top=z0+2*(.02+t*.15)+hs;box(cx,0,top,.09,.09,.06,'b2',.008);tube([(cx+.05,.05,.25),(cx+.07,.03,z0+.1+t*.1),(cx+.04,.03,top)],.006,'dark',1)
        for k in range(4):   # Flächenantennen mit Strahlerzellen
            a=k*math.pi/2+math.pi/4;tl=math.radians(-86+t*78)
            def pan():
                box(.015,0,-.015,.022,.2,.27,'b',.006);box(.0285,0,.0,.006,.18,.24,'cell',0);[box(.032,-.075+j*.03,.0,.004,.003,.24,'gun',0) for j in range(6)];[box(.032,0,.0+j*.03,.004,.18,.003,'gun',0) for j in range(1,8)];box(.004,0,.03,.03,.06,.16,'gun',.004);box(.0285,.0,.243,.008,.1,.01,'team',0)
            xf(pan,Matrix.Translation((cx,0,top+.03))@Matrix.Rotation(a,4,'Z')@Matrix.Translation((.05+t*.03,0,0))@Matrix.Rotation(-tl*.0+math.radians(-(1-t)*4),4,'Y')@Matrix.Translation((0,0,-.0-(1-t)*.23)))
        cyl(cx,0,top+.06,.012,.05+t*.14,'z','gun',8);ball(cx,0,top+.12+t*.14,.016,'red',seg=10);ant(-.5,.2,.34,.32);ant(-.5,-.2,.34,.26)
        both(lambda s:[(cyl(x,s*(.26+t*.08),.14-t*.13,.014,.05+t*.12,'z','steel',10),cyl(x,s*(.26+t*.08),.11-t*.11,.036,.014,'z','b2',12),box(x,s*(.22+t*.04),.15,.03,.1+t*.08,.03,'gun',.004)) for x in(-.05,-.5)])
    return dict(s=1.06,anim=kit.states(H,n,f),na=n,dp=[0,n])
@unit
def demo(T,B):
    """Sprengwagen: gepanzerter Laster voller Fässer und Sprengköpfe"""
    truckbase();box(-.2,0,.18,.58,.44,.04,'b',.008);both(lambda s:prof([(-.5,.22),(.08,.22),(.08,.3),(-.5,.28)],s*.21,s*.235,'team',.004))
    for i in range(3):
        for s in(-1,1):cyl(-.4+i*.18,s*.1,.22,.075,.17,'z','red',18);cyl(-.4+i*.18,s*.1,.27,.078,.03,'z','haz',18);cyl(-.4+i*.18,s*.1,.39,.03,.01,'z','steel',10)
    cyl(-.22,0,.4,.06,.36,'x','crane',18,cx=True);cyl(-.04,0,.4,.06,.08,'x','red',18,r2=.01);tube([(-.4,.1,.4),(-.3,0,.48),(-.2,-.1,.4),(-.05,.08,.4)],.007,'dark');box(-.44,0,.4,.07,.1,.07,'b2',.006);box(-.44,0,.47,.03,.03,.02,'hot',.004);spikes([(.62,y,.16,85) for y in(-.15,0,.15)],.12,.018);return dict(s=1.0)
@unit
def tunnel(T,B):
    """Tunnelpanzer: gewaltiger Bohrkopf"""
    H=kit.CUR;n=8
    def base():
        L,W=.84,.6
        def tr(s):track(s*(W/2-.07),-.52,.26,.13,.2,5)
        both(tr);loft([(-.54,[(.16,.1),(.17,.2),(.15,.33),(.08,.36)]),(.1,[(.17,.1),(.19,.22),(.17,.36),(.09,.39)]),(.24,[(.16,.1),(.18,.2),(.16,.33),(.09,.36)])],'b',.012);both(lambda s:(prof([(-.52,.225),(.24,.225),(.2,.26),(-.5,.26)],s*.17,s*.31,'b',.005),prof([(-.46,.262),(.12,.262),(.06,.33),(-.44,.31)],s*.17,s*.21,'team',.004),tube([(-.36,s*.13,.32),(-.5,s*.14,.46)],.024,'rust')))
        cyl(.22,0,.22,.19,.07,'x','b2',28);cyl(.29,0,.22,.175,.46,'x','steel',28,r2=.012)
        for k in range(3):   # Schneidwendel
            P=[]
            for i in range(26):t=i/25;a=k*2.094+t*7.5;r=.178*(1-t)+.012;P.append((.29+t*.45,math.cos(a)*r,.22+math.sin(a)*r))
            tube(P,.016,'gun',2)
            for i in range(2,24,3):t=i/25;a=k*2.094+t*7.5;r=.178*(1-t)+.02;ball(.29+t*.45,math.cos(a)*r,.22+math.sin(a)*r,.02,'steel',seg=8)
        grille(-.34,0,.362,.2,.18,6,glow='hot');box(-.04,0,.385,.16,.14,.02,'team',.004);hatch(-.04,0,.4,.045);box(.14,0,.375,.03,.14,.04,'glass',.004);both(lambda s:barrel(.1,s*.24,.3,.2,.02,brake=0,sleeve=False))
    def f(i):
        t=i/(n-1);xf(base,Matrix.Translation((.12*t,0,-.72*t**1.5))@Matrix.Translation((.3,0,0))@Matrix.Rotation(math.radians(34*min(1,t*1.6)),4,'Y')@Matrix.Translation((-.3,0,0)))
        if i:   # aufgeworfene Erde
            rn=random.Random(3)
            for k in range(46):a=rn.uniform(0,6.28);d=rn.uniform(.3,.46);q=rn.uniform(.03,.075)*min(1,t*1.8);ball(.22+math.cos(a)*d*1.15,math.sin(a)*d,.0,q,'soil',(1.3,1.1,.8),8)
            mesh([(.22+math.cos(k*math.pi/16)*.42*t,math.sin(k*math.pi/16)*.36*t,.002) for k in range(32)],[tuple(range(32))],'soil2',0) if i==n-1 else None
    return dict(s=1.06,anim=kit.states(H,n,f),na=n,dp=[0,n],cut=1)

@unit
def hovt(T,B):
    """Schwebepanzer: Magnetkissen, Doppelschienenkanone"""
    P=[(.5,.12),(.4,.24),(-.36,.27),(-.5,.18)];plan([(x*.9,y*.9) for x,y in P],.07,.13,'gun',bev=.01);plan(P,.13,.2,'b',bev=.014);plan(P,.2,.29,'b',top=[(.24,.08),(.18,.16),(-.34,.18),(-.42,.12)],bev=.014)
    both(lambda s:([cyl(x,s*.2,.045,.085,.05,'z','gun',20) for x in(.24,-.05,-.32)],[cyl(x,s*.2,.042,.06,.006,'z','amb',20) for x in(.24,-.05,-.32)],box(-.05,s*.262,.14,.4,.014,.045,'team',.004),box(-.38,s*.13,.26,.16,.1,.07,'b2',.012),cyl(-.47,s*.13,.295,.03,.03,Matrix.Rotation(-math.pi/2,4,'Y'),'amb',14),lamp(.46,s*.1,.17,.016)))
    T_(T);cyl(-.04,0,.285,.13,.025,'z','gun',24);plan([(.17,.05),(.1,.13),(-.14,.15),(-.24,.08)],.305,.4,'b',top=.72,bev=.012);both(lambda s:box(-.05,s*.112,.375,.16,.05,.012,'team',.003,(s*-38,0,0)));cyl(-.1,0,.4,.03,.03,'z','gun',14);ball(-.1,0,.43,.026,'amb',seg=12)
    T_(B);both(lambda s:(box(.34,s*.038,.32,.52,.026,.055,'gun',.006),[box(.2+i*.1,s*.038,.314,.03,.036,.068,'steel',.003) for i in range(4)]));box(.12,0,.31,.1,.13,.075,'b2',.012);box(.36,0,.335,.44,.03,.014,'amb',.002);return dict(piv=(-.04,0),s=1.0)
# ================================================================ Läufer
def leg(P,r,m='gun',jm='steel'):
    """Bein aus Gelenkpunkten P (Hüfte..Fuß) mit gepanzerten Segmenten"""
    for a,b in zip(P,P[1:]):
        a,b=Vector(a),Vector(b);d=b-a;L=d.length;R=Matrix.Translation(a)@d.to_track_quat('Z','Y').to_matrix().to_4x4()
        for sx,sy,z0,z1,mm in((r*1.1,r*1.1,0,L,m),(r*2,r*2,L*.2,L*.8,'b')):
            o=box(0,0,z0,sx,sy,z1-z0,mm,.008);o.data.transform(R)
        cyl(a.x,a.y,a.z,r*1.05,r*2.6,'y',jm,14,cx=True)
@unit
def walk(T,B):
    """Kampfläufer: Zweibeiner mit Langrohrkanone unter dem Rumpf"""
    fr={}
    def body(dz):
        z=.92+dz
        loft([(-.3,[(.1,z),(.16,z+.06),(.14,z+.2),(.08,z+.23)]),(.05,[(.12,z-.03),(.2,z+.05),(.17,z+.23),(.1,z+.27)]),(.3,[(.07,z+.02),(.12,z+.07),(.1,z+.16),(.05,z+.18)])],'b',.014);box(.26,0,z+.115,.02,.16,.05,'glass',.004,(0,-40,0))
        both(lambda s:(box(-.04,s*.21,z+.04,.26,.05,.16,'team',.012),pod(-.1,s*.2,z+.29,2,2,.024,.2,'b2','red',el=8),lamp(.27,s*.07,z+.05,.018),cyl(-.02,s*.16,z,.07,.08,'y','gun',18,cx=True)));barrel(.12,0,z-.02,.56,.032,brake=2,sleeve=False);box(.08,0,z-.07,.22,.13,.1,'b2',.014);grille(-.27,0,z+.21,.12,.16,4);ant(-.24,.1,z+.22,.3)
    H=kit.CUR;NA=6;sets=[]
    for p in range(NA):
        A=[];group(A);ph=2*math.pi*p/NA;body(.018*math.cos(2*ph))
        for s in(-1,1):
            q=ph+(0 if s>0 else math.pi);sw=math.sin(q)*.24;up=max(0,math.cos(q))*.16;z=.92+.018*math.cos(2*ph)
            leg([(-.02,s*.2,z),(.13+sw*.45,s*.22,.56+up*.5),(-.14+sw*.75,s*.22,.3+up*.9),(.0+sw,s*.22,.06+up)],.042);box(.05+sw,s*.22,up,.3,.17,.05,'b2',.01);[box(.2+sw,s*.22+k*.06,up,.1,.035,.035,'steel',.005) for k in(-1,1)]
        A2=kit.fuse(A);sets.append(A2);H.extend(A2)
    def anim(p,n):
        for i,A in enumerate(sets):
            for o in A:o.visible_camera=i==p;o.hide_render=i!=p
    return dict(na=NA,anim=anim,s=.82)
@unit
def jugg(T,B):
    """Juggernaut: Artillerieläufer; stemmt sich zum Feuern tief in den Boden (6 Schritte + 6 Aufstellstufen)"""
    H=kit.CUR
    def f(i):
        w=i<6;p=i if w else 0;t=0 if w else (i-6)/5;ph=2*math.pi*p/6;z=.62+(.015*math.cos(2*ph) if w else 0)-t*.26;el=8+t*32
        plan([(.2,.14),(.12,.22),(-.26,.24),(-.34,.16)],z,z+.26,'b',top=.86,bev=.016);both(lambda s:(xf(lambda:(box(0,0,0,.26,.03,.15,'team',.008),box(-.05,.0,.15,.14,.035,.02,'b2',.004)),Matrix.Translation((-.08,s*(.235+t*.06),z+.06))@Matrix.Rotation(math.radians(-s*t*38),4,'X')),box(-.22,s*.1,z+.25,.14,.1,.05,'b2',.008)));box(.12,0,z+.07+t*.05,.16,.34,.15,'b2',.016)
        for y in(-.1,0,.1):barrel(.14,y,z+.15+t*.05,.56+t*.1,.024,brake=2,el=el,sleeve=False)
        hatch(-.06,0,z+.262,.05);grille(-.3,0,z+.2,.02,.2,4);ant(-.26,.18,z+.24,.3);both(lambda s:lamp(.2,s*.17,z+.05,.018))
        for s in(-1,1):
            q=ph+(0 if s>0 else math.pi);sw=math.sin(q)*.18 if w else 0;up=max(0,math.cos(q))*.1 if w else 0;o=t*.17;bk=t*.1
            if not w and s>0:up=(1-t)*.0
            leg([(-.04,s*.22,z+.05),(-.16+sw*.4-bk,s*(.28+o),.36+up*.6-t*.02),(.0+sw,s*(.28+o*1.1),.08+up)],.055);box(.03+sw,s*(.28+o*1.1),up-t*.02,.34,.2,.06,'b2',.012);box(-.18+sw,s*(.28+o*1.1),up,.08,.12,.04,'steel',.006)
            if t>0:[cyl(.03+x,s*(.28+o*1.1)+y,.0,.018,.05+.06*t,'z','steel',8) for x in(-.13,.13) for y in(-.07,.07)]
        if t>0:   # Heckstütze
            tube([(-.28,0,z+.08),(-.28-t*.24,0,.03)],.035,'steel');box(-.28-t*.26,0,0,.14,.26,.04,'b2',.01)
    return dict(na=12,anim=kit.states(H,12,f),s=.98,walk=6,dp=[6,6])
@unit
def spider(T,B):
    """Spinnenläufer: flacher Leib auf vier Beinen, Rotorkanone"""
    H=kit.CUR;NA=6;sets=[]
    for p in range(NA):
        A=[];group(A);ph=2*math.pi*p/NA;z=.3+.012*math.cos(2*ph)
        plan([(.32,.03),(.16,.17),(-.18,.19),(-.36,.06)],z,z+.09,'b',top=[(.36,.02),(.2,.2),(-.2,.22),(-.42,.07)],bev=.008);plan([(.36,.02),(.2,.2),(-.2,.22),(-.42,.07)],z+.09,z+.2,'b',top=[(.1,.02),(.06,.08),(-.14,.1),(-.24,.03)],bev=.01)
        both(lambda s:(box(-.02,s*.15,z+.135,.24,.07,.012,'team',.003,(s*-40,0,0)),ball(.26,s*.07,z+.12,.025,'hot',seg=10),spikes([(-.3,s*.08,z+.15,-60)],.12,.02)));grille(-.2,0,z+.18,.08,.1,4,glow='hot')
        cyl(.02,0,z+.2,.07,.03,'z','gun',18);box(.04,0,z+.22,.16,.1,.09,'b2',.012);[cyl(.1,math.cos(k*1.571)*.024,z+.265+math.sin(k*1.571)*.024,.011,.34,'x','gun',8) for k in range(4)];cyl(.3,0,z+.265,.04,.03,'x','steel',16);cyl(.42,0,z+.265,.038,.02,'x','steel',16)
        for i,(hx,hy) in enumerate(((.17,.16),(.17,-.16),(-.2,.17),(-.2,-.17))):
            q=ph+(0 if i in(0,3) else math.pi);sw=math.sin(q)*.1;up=max(0,math.cos(q))*.1;s=1 if hy>0 else -1;f=1 if hx>0 else -1
            a,b,c=Vector((hx,hy,z+.08)),Vector((hx+f*.16+sw*.5,hy+s*.2,z+.3+up*.5)),Vector((hx+f*.3+sw,hy+s*.36,.02+up))
            for u,v,w,mm in((a,b,.045,'b'),(b,c,.036,'gun')):
                d=v-u;R=Matrix.Translation(u)@d.to_track_quat('Z','Y').to_matrix().to_4x4();o=cyl(0,0,0,w,d.length,'z',mm,6,r2=w*.45 if mm=='gun' else w*1.15,bev=.004);o.data.transform(R)
            ball(b.x,b.y,b.z,.05,'team',seg=12);ball(a.x,a.y,a.z,.05,'steel',seg=12);cyl(c.x,c.y,0+up,.045,.03,'z','steel',8,r2=.02)
        A2=kit.fuse(A);sets.append(A2);H.extend(A2)
    def anim(p,n):
        for i,A in enumerate(sets):
            for o in A:o.visible_camera=i==p;o.hide_render=i!=p
    return dict(na=NA,anim=anim,s=.95)
@unit
def amph(T,B):
    """Schwimmpanzer: Bootsrumpf auf Ketten"""
    g=G();both(lambda s:track(s*.215,-.46,.4,.11,.17,6));loft([(-.5,[(.14,.1),(.24,.2),(.25,.27),(.2,.28)]),(.12,[(.15,.06),(.26,.18),(.27,.26),(.21,.27)]),(.4,[(.1,.1),(.2,.2),(.21,.26),(.15,.265)]),(.58,[(.02,.2),(.05,.24),(.06,.26),(.03,.262)])],'b',.012)
    both(lambda s:(box(-.1,s*.262,.2,.5,.02,.055,'team',.004),cyl(-.5,s*.12,.15,.06,.05,Matrix.Rotation(-math.pi/2,4,'Y'),'gun',18)));prof([(.32,.275),(.46,.265),(.4,.36),(.38,.36)],-.17,.17,'b2',.004);grille(-.36,0,.285,.16,.24,6,glow='hot' if g else None)
    T_(T);cyl(-.02,0,.275,.13,.03,'z','gun',22);plan([(.15,.05),(.08,.12),(-.12,.13),(-.2,.07)],.3,.39,'b',top=.76);both(lambda s:box(-.03,s*.112,.335,.16,.025,.05,'team',.004,(s*-28,0,0)));hatch(-.05,0,.39,.048);ant(-.14,.07,.38,.26);T_(B);box(.13,0,.31,.07,.09,.06,'b2',.01);barrel(.13,0,.34,.42,.018,brake=2 if g else 1);return dict(piv=(-.02,0),s=.98)
@unit
def hover(T,B):
    """Luftkissenboot: segmentierte Schürze, Staurohre, zwei Schwenkpropeller im Ring"""
    P=[(.56,.1),(.42,.27),(-.46,.31),(-.58,.24)];plan([(x*1.05,y*1.08) for x,y in P],.0,.05,'rub',top=[(x*1.06,y*1.1) for x,y in P],bev=.02);plan([(x*1.06,y*1.1) for x,y in P],.05,.13,'rub',top=P,bev=.02)
    both(lambda s:[box(-.5+i*.07,s*.318,.015,.012,.03,.1,'dark',.003,(s*8,0,0)) for i in range(14)]);plan(P,.13,.175,'b2',bev=.008);plan([(x*.97,y*.97) for x,y in P],.175,.2,'b',top=.98,bev=.008);box(-.0,0,.2,.56,.3,.006,'dark',0);[box(-.22+i*.09,0,.205,.012,.28,.006,'b2',0) for i in range(6)]
    both(lambda s:(prof([(-.42,.2),(.3,.2),(.24,.29),(-.36,.3)],s*.19,s*.275,'b',.012),box(-.06,s*.279,.215,.42,.012,.05,'team',.003),box(-.02,s*.232,.298,.3,.03,.008,'cell',0),cyl(-.16,s*.232,.29,.03,.03,'z','gun',14),box(-.47,s*.16,.2,.09,.05,.12,'b2',.01),lamp(.5,s*.1,.17,.016)))
    for s in(-1,1):
        m=24;v=[];fa=[];y,z,r=s*.16,.41,.14
        for k in range(m):a=2*math.pi*k/m;c_,s_=math.cos(a),math.sin(a);v+=[(-.54,y+c_*r,z+s_*r),(-.53,y+c_*(r+.025),z+s_*(r+.025)),(-.42,y+c_*(r+.03),z+s_*(r+.03)),(-.41,y+c_*r,z+s_*r)]
        for k in range(m):q=k*4;w=((k+1)%m)*4;fa+=[(q+j,q+(j+1)%4,w+(j+1)%4,w+j) for j in range(4)]
        mesh(v,fa,'b2',.003,2,True);prof([(-.55,.545),(-.4,.545),(-.42,.575),(-.53,.575)],y-.06,y+.06,'team',.004)
        ball(-.46,y,z,.034,'b2',(1.6,1,1),12);[box(-.555,y,z+q,.03,.27,.008,'b2',0) for q in(-.05,.05)]
    H0=kit.CUR;PS=[]   # vier Propellerstellungen (Sechsblatt: nach 60 Grad deckungsgleich)
    for p in range(4):
        A=kit.group([])
        for s in(-1,1):
            for k in range(6):o=box(0,0,0,.014,.036,.132,'gun',.002);o.data.transform(Matrix.Translation((-.47,s*.16,.41))@Matrix.Rotation(s*(k*math.pi/3+p*math.pi/12+.3),4,'X')@Matrix.Rotation(.4,4,'Z'))
        PS.append(kit.fuse(A))
    kit.group(H0)
    prof([(.5,.17),(.66,.05),(.69,.07),(.53,.21)],-.11,.11,'gun',.005);both(lambda s:box(.6,s*.1,.11,.2,.012,.02,'team',.002,(0,38,0)))
    prof([(.1,.29),(.33,.28),(.27,.4),(.12,.41)],.15,.28,'b',.012);prof([(.325,.3),(.272,.392),(.255,.392),(.3,.295)],.165,.265,'glass',.002);T_(T);cyl(.12,-.21,.29,.06,.03,'z','gun',16);box(.12,-.21,.315,.1,.08,.05,'b2',.01);box(.1,-.21,.363,.05,.05,.01,'team',.002);T_(B);both(lambda q:cyl(.16,-.21+q*.016,.34,.01,.17,'x','gun',10));H0[:]=kit.fuse(H0)+[o for A in PS for o in A]
    def anim(p,n):
        for i,A in enumerate(PS):
            for o in A:o.visible_camera=i==p;o.hide_render=i!=p
    return dict(s=1.1,na=4,anim=anim)
# ================================================================ Luft (schwebt, Schatten zeichnet das Spiel)
def wing(P,z,th,m='b',bev=.004,mirror=True):
    """Tragfläche: P Grundriss einer Seite (y>0)"""
    for s in((1,-1) if mirror else (1,)):plan([(x,s*y) for x,y in P],z,z+th,m,mirror=False,bev=bev)
def fin(P,y,th=.014,m='b',cant=0):
    for s in(-1,1):
        o=prof(P,-th/2,th/2,m,.003);o.data.transform(Matrix.Translation((0,s*y,0))@Matrix.Rotation(math.radians(-cant*s),4,'X'))
def rotor(x,y,z,r,n=4,m='gun',w=.035):
    cyl(x,y,z-.03,.03,.05,'z','steel',12)
    for k in range(n):o=box(r/2,0,-.004,r,w,.008,m,.001);o.data.transform(Matrix.Translation((x,y,z))@Matrix.Rotation(k*2*math.pi/n+.3,4,'Z'));o=box(r*.93,0,-.0045,r*.1,w*1.02,.0095,'crane',0);o.data.transform(Matrix.Translation((x,y,z))@Matrix.Rotation(k*2*math.pi/n+.3,4,'Z'))
STY.update(heli='A',trans='A',jet='A',bomber='A',sbomb='A',zep='G')
@unit
def heli(T,B):
    """Kampfhubschrauber: Tandemcockpit, Stummelflügel mit Raketen; Rotor dreht als eigenes Blatt"""
    loft([(-.12,[(.05,.05),(.12,.12),(.12,.24),(.07,.28)]),(.18,[(.05,.03),(.11,.1),(.1,.22),(.05,.25)]),(.42,[(.03,.05),(.06,.1),(.05,.15),(.03,.165)])],'b',.012);loft([(-.12,[(.05,.08),(.11,.14),(.1,.24),(.06,.27)]),(-.34,[(.02,.17),(.04,.2),(.035,.24),(.02,.255)]),(-.66,[(.012,.21),(.022,.225),(.02,.245),(.012,.255)])],'b',.008)
    loft([(.1,[(.055,.23),(.075,.25),(.045,.3),(.02,.315)]),(.24,[(.045,.2),(.068,.215),(.045,.265),(.02,.28)]),(.37,[(.02,.15),(.035,.16),(.02,.18),(.01,.185)])],'glass',.004);box(-.04,0,.27,.26,.12,.07,'b2',.016);both(lambda s:(cyl(-.18,s*.075,.3,.03,.09,Matrix.Rotation(-math.pi/2,4,'Y'),'rust',14),plan([(.08,s*.1),(.03,s*.32),(-.08,s*.32),(-.08,s*.1)],.12,.14,'b',mirror=False,bev=.004),box(-.025,s*.325,.1,.14,.014,.09,'team',.003),pod(.01,s*.2,.09,2,2,.02,.17,'b2','red'),pod(.0,s*.285,.095,1,2,.018,.2,'b2','white'),box(-.02,s*.124,.14,.16,.008,.07,'team',.002)))
    prof([(-.6,.23),(-.7,.42),(-.63,.43),(-.52,.24)],-.01,.01,'team',.003);wing([(-.6,.01),(-.62,.13),(-.68,.13),(-.68,.01)],.235,.012,'b2');[box(-.665,.028,.36,.012,.006,.17,'gun',.001,(0,q,0)) for q in(20,110)];cyl(-.665,.015,.445,.014,.02,'y','steel',10)
    cyl(.34,0,.045,.03,.03,'z','gun',12);both(lambda s:cyl(.34,s*.01,.04,.009,.17,'x','gun',8));both(lambda s:tube([(.12,s*.09,.08),(.14,s*.14,.0)],.012,'steel'));T_(T);rotor(-.02,0,.375,.52,4);return dict(air=1,s=1.0)
@unit
def trans(T,B):
    """Schwerlastträger: Rückgrat mit vier ummantelten Hubrotoren; Greifarme klappen nach unten aus (4 Stufen)"""
    H=kit.CUR;n=4
    def f(i):
        t=i/(n-1);z=.42
        loft([(-.52,[(.05,z),(.09,z+.05),(.08,z+.13),(.04,z+.16)]),(-.3,[(.08,z-.03),(.13,z+.04),(.11,z+.15),(.06,z+.19)]),(.26,[(.08,z-.03),(.14,z+.04),(.12,z+.15),(.06,z+.18)]),(.46,[(.06,z-.02),(.1,z+.03),(.08,z+.11),(.04,z+.13)]),(.6,[(.02,z+.02),(.04,z+.04),(.03,z+.07),(.015,z+.08)])],'b',.012)
        loft([(.3,[(.1,z+.1),(.123,z+.125),(.07,z+.19),(.03,z+.2)]),(.47,[(.06,z+.07),(.085,z+.085),(.05,z+.13),(.02,z+.138)]),(.57,[(.025,z+.055),(.036,z+.06),(.02,z+.083),(.01,z+.086)])],'glass',.003)
        box(-.06,0,z+.178,.3,.13,.03,'b2',.01);box(-.1,0,z+.206,.16,.07,.01,'team',.003);grille(-.3,0,z+.19,.12,.12,5);both(lambda s:(box(-.02,s*.128,z+.05,.34,.02,.06,'team',.004),lamp(.5,s*.07,z+.03,.014),box(-.46,s*.0,z+.1,.02,.02,.02,'red',0)))
        prof([(-.42,z+.14),(-.56,z+.33),(-.64,z+.33),(-.56,z+.13)],-.012,.012,'team',.003)
        for x,r in((.3,.2),(-.34,.2)):
            for s in(-1,1):
                y=s*.4;prof([(x-.05,z+.06),(x+.06,z+.05),(x+.05,z+.09),(x-.04,z+.1)],s*.1,s*.24,'b2',.006)
                m=22;v=[];fa=[]
                for k in range(m):
                    a=2*math.pi*k/m;c_,s_=math.cos(a),math.sin(a);v+=[(x+c_*r,y+s_*r,z+.02),(x+c_*(r+.03),y+s_*(r+.03),z+.045),(x+c_*(r+.024),y+s_*(r+.024),z+.12),(x+c_*(r-.004),y+s_*(r-.004),z+.13)]
                for k in range(m):q=k*4;w=((k+1)%m)*4;fa+=[(q+j,q+(j+1)%4,w+(j+1)%4,w+j) for j in range(4)]
                mesh(v,fa,'b',.003,2,True);tube([(x+math.cos(a*math.pi/12)*(r+.028),y+math.sin(a*math.pi/12)*(r+.028),z+.085) for a in range(24)],.008,'team',1,True)
                [box(x+math.cos(a)*r*.5,y+math.sin(a)*r*.5,z+.045,r,.02,.02,'b2',.002,(0,0,math.degrees(a))) for a in(.6,2.69,4.78)];cyl(x,y,z+.04,.035,.07,'z','b2',14);cyl(x,y,z+.11,.03,.012,'z','gun',12)
        # Greifarme: vier Paare Klauen
        for x in(.2,-.2):
            for s in(-1,1):
                a0=math.radians(-80+t*98);M=Matrix.Translation((x,s*.1,z-.01))@Matrix.Rotation(-s*a0 if 0 else s*(math.pi/2-a0) if 0 else 0,4,'X')
                p0=Vector((x,s*.1,z));ln=.24;p1=p0+Vector((0,s*math.cos(math.radians(8+t*22))*ln*(1 if t>0 else .9),-math.sin(math.radians(8+t*22))*ln));p2=p1+Vector((0,-s*(.18-.18*t+.0),-(.02+.26*t)));p3=p2+Vector((0,-s*.07,-.012))
                for u_,w_,r_,mm in((p0,p1,.022,'b2'),(p1,p2,.018,'steel'),(p2,p3,.016,'crane')):tube([tuple(u_),tuple(w_)],r_,mm,2)
                ball(*p1,.03,'team',seg=10)
        box(0,0,z-.05,.5,.1,.03,'gun',.006)
    return dict(air=1,s=1.15,anim=kit.states(H,n,f),na=n,dp=[0,n])
def exhaust(x,y,z,r):cyl(x,y,z,r,.09,Matrix.Rotation(-math.pi/2,4,'Y'),'gun',18,r2=r*.82);cyl(x-.085,y,z,r*.66,.012,Matrix.Rotation(-math.pi/2,4,'Y'),'hot',16)
@unit
def jet(T,B):
    loft([(.62,[(.006,.12),(.01,.122),(.01,.126),(.005,.128)]),(.38,[(.03,.08),(.05,.11),(.045,.15),(.025,.17)]),(.1,[(.07,.06),(.11,.1),(.09,.17),(.05,.2)]),(-.3,[(.08,.06),(.13,.1),(.11,.17),(.06,.195)]),(-.5,[(.07,.08),(.1,.1),(.09,.15),(.05,.165)])],'b',.008);loft([(.4,[(.02,.15),(.028,.16),(.018,.18),(.008,.185)]),(.26,[(.035,.17),(.045,.185),(.03,.225),(.012,.235)]),(.1,[(.03,.18),(.04,.19),(.025,.21),(.01,.215)])],'glass',.003)
    wing([(.2,.08),(-.22,.5),(-.34,.5),(-.32,.08)],.1,.016);wing([(-.12,.4),(-.225,.505),(-.345,.505),(-.335,.4)],.103,.018,'team');wing([(.32,.05),(.2,.2),(.14,.2),(.16,.05)],.12,.012);wing([(-.38,.08),(-.54,.26),(-.6,.26),(-.52,.08)],.11,.012,'b2');fin([(-.24,.16),(-.42,.36),(-.52,.36),(-.48,.15)],.09,.014,'team',22)
    both(lambda s:(exhaust(-.48,s*.055,.12,.046),box(.12,s*.115,.075,.22,.05,.07,'b2',.012),box(.235,s*.115,.082,.01,.036,.052,'dark',0),cyl(-.12,s*.3,.085,.015,.22,'x','white',10),cyl(.1,s*.3,.085,.015,.05,'x','red',10,r2=.002)));box(-.12,0,.196,.22,.06,.01,'team',.003);return dict(air=1,s=1.05)
@unit
def bomber(T,B):
    loft([(.55,[(.02,.13),(.04,.15),(.035,.18),(.02,.19)]),(.38,[(.05,.08),(.085,.13),(.075,.2),(.04,.23)]),(-.3,[(.06,.07),(.095,.12),(.085,.2),(.05,.23)]),(-.62,[(.02,.15),(.035,.17),(.03,.21),(.02,.22)])],'b',.012);loft([(.5,[(.03,.165),(.045,.175),(.03,.2),(.015,.21)]),(.36,[(.05,.19),(.07,.2),(.045,.245),(.02,.255)])],'glass',.003)
    wing([(.24,.07),(-.1,.78),(-.22,.78),(-.12,.07)],.16,.02);wing([(-.02,.62),(-.1,.785),(-.225,.785),(-.2,.62)],.163,.022,'team');wing([(-.5,.02),(-.62,.26),(-.7,.26),(-.64,.02)],.19,.014,'b2');prof([(-.44,.2),(-.6,.44),(-.7,.44),(-.64,.2)],-.012,.012,'team',.003)
    for y,x in((.24,.12),(.46,.0)):
        both(lambda s:(cyl(x-.18,s*y,.125,.04,.24,'x','b2',18,bev=.01),cyl(x+.055,s*y,.125,.03,.01,'x','dark',16),cyl(x-.18,s*y,.125,.028,.02,Matrix.Rotation(-math.pi/2,4,'Y'),'hot',14,r2=.02)))
    box(.05,0,.075,.34,.09,.01,'dark',0);box(-.05,0,.229,.3,.05,.008,'b2',.002);return dict(air=1,s=1.15)
@unit
def sbomb(T,B):
    """Tarnbomber: Nurflügler mit Sägezahn-Hinterkante"""
    P=[(.36,0),(-.3,.8),(-.4,.76),(-.16,.44),(-.3,.26),(-.14,.12),(-.26,0)]
    plan(P,.1,.13,'st',top=[(.33,0),(-.3,.78),(-.385,.75),(-.15,.43),(-.28,.26),(-.12,.12),(-.24,0)],bev=.004);loft([(.33,[(.01,.12),(.02,.125),(.015,.135),(.005,.14)]),(.12,[(.1,.12),(.12,.13),(.07,.19),(.03,.2)]),(-.16,[(.06,.12),(.09,.13),(.05,.165),(.02,.17)])],'st',.01);both(lambda s:(box(-.02,s*.17,.13,.18,.07,.03,'st',.012),box(.07,s*.17,.137,.01,.055,.018,'dark',0),plan([(-.12,s*.56),(-.29,s*.775),(-.37,s*.745),(-.24,s*.56)],.128,.134,'team',mirror=False,bev=0)));loft([(.22,[(.03,.165),(.045,.168),(.03,.18),(.01,.185)]),(.12,[(.06,.18),(.075,.183),(.04,.205),(.015,.21)])],'glass',.002);return dict(air=1,s=1.1)
@unit
def zep(T,B):
    """Luftschiff: gepanzerter Riese mit Spanten und Gondel"""
    H=kit.CUR;n=4
    def base():
     X=[(-.95,.03),(-.82,.13),(-.55,.225),(-.2,.27),(.2,.265),(.55,.2),(.8,.1),(.92,.02)];n=8;zc=.42
     loft([(x,[(math.sin(k*math.pi/n)*r,zc-math.cos(k*math.pi/n)*r) for k in range(1,n)]) for x,r in X],'b',.006)
     for x,r in X[1:-1]:tube([(x,math.cos(a*math.pi/12)*(r+.004),zc+math.sin(a*math.pi/12)*(r+.004)) for a in range(24)],.012,'b2',2,True)
     loft([(.92,[(.012,zc-.015),(.02,zc),(.012,zc+.015)]),(.8,[(.075,zc-.07),(.104,zc),(.075,zc+.075)]),(.62,[(.13,zc-.125),(.178,zc),(.13,zc+.132)])],'team',.004);[(fin([(-.6,zc+.12),(-.86,zc+.4),(-1.02,zc+.4),(-.9,zc+.06)],0,.02,'team') if k==0 else None) for k in(0,)];wing([(-.58,.16),(-.84,.42),(-1.0,.42),(-.88,.08)],zc-.01,.02,'team')
     loft([(-.35,[(.05,.02),(.08,.06),(.08,.16),(.07,.18)]),(.3,[(.05,.02),(.08,.06),(.08,.16),(.07,.18)]),(.45,[(.02,.08),(.04,.1),(.05,.16),(.05,.18)])],'b2',.01);both(lambda s:([box(-.2+i*.11,s*.082,.1,.06,.008,.04,'lit',0) for i in range(5)],tube([(-.3,s*.2,.28),(-.3,s*.36,.24)],.016,'steel'),cyl(-.42,s*.38,.23,.05,.22,'x','rust',16),cyl(-.43,s*.38,.23,.035,.02,Matrix.Rotation(-math.pi/2,4,'Y'),'hot',14)));box(.0,0,zc+.262,.5,.1,.02,'team',.004);spikes([(.86,0,zc,90)],.2,.03)
    def f(i):
        t=i/(n-1);base()
        for x in(-.52,-.0,.5):   # drei Klammerpaare
            box(x,0,.13 if abs(x)>.4 else .0,.05,.2,.03,'gun',.005)
            for s in(-1,1):
                zt=.2 if abs(x)>.4 else .12;p0=(x,s*.1,zt);p1=(x,s*(.14+.08*t),zt-.03-.02*t);p2=(x,s*(.1+.13*t),zt-.07-.2*t);p3=(x,s*(.05+.1*t),zt-.075-.22*t);tube([p0,p1],.018,'b2');tube([p1,p2],.015,'steel');tube([p2,p3],.014,'crane');ball(*p1,.024,'team',seg=8)
    return dict(air=1,s=1.0,anim=kit.states(H,n,f),na=n,dp=[0,n])
# ================================================================ See (Wasserlinie z=0)
STY.update({k:'N' for k in('boat','dest','cruiser','frig','sub','mship','lst','rship')})
def shipL(L,W,h=.13,bow=.2,m='b',tm='team',deck='deck'):
    a,x=L/2,W/2;S=[(-a,[(x*.62,-.06),(x*.8,-.0),(x*.88,h)]),(-a*.55,[(x*.8,-.06),(x*.97,0),(x,h)]),(a*.3,[(x*.72,-.06),(x*.92,0),(x*.98,h*1.05)]),(a*.72,[(x*.26,-.06),(x*.42,0),(x*.62,h*1.3)]),(a,[(.004,-.06),(.008,0),(.02,h*1.75)])]
    loft(S,m,.006);loft([(x_,[(p[0][0]*1.02+.002,-.05),(p[1][0]*1.012,-.005),(p[1][0]*1.012+(p[2][0]-p[1][0])*.18,.022)]) for x_,p in S],'rust',.002)
    loft([(x_-(.03 if i==4 else 0),[(max(.004,p[2][0]-.018),p[2][1]-.005),(max(.004,p[2][0]-.018),p[2][1]+.004)]) for i,(x_,p) in enumerate(S)],deck,0)
    return h
def shipD(L,W,h,num=2):
    """Ausrüstung: Bullaugen, Anker mit Rostfahne, Rumpfnummer, Poller, Lüfter, Rettungsinseln"""
    a=L/2
    for s in(-1,1):
        n=int(L/.075)
        for i in range(n):
            x=-a*.86+(a*1.35)*i/(n-1)
            if abs(x)<a*.8:cyl(x,s*(W/2*(.955 if x<a*.35 else .955-(x/a-.35)*.75)),h*.72,.0075,.012,'y','dark',8,cx=True,bev=0)
        cyl(a*.74,s*W*.235,h*.86,.014,.02,'y','gun',10,cx=True);box(a*.72,s*W*.238,h*.45,.02,.012,.055,'rust',.003)
        for k in range(num):box(a*.56-k*.035,s*W*.352,h*.72,.018,.01,.05,'white',0,(0,0,-s*24))
        for x in(-.8,-.45,.1,.5):cyl(a*x,s*W*.4*(1 if x<.4 else .75),h+(.01 if x>.3 else 0),.008,.022,'z','gun',8)
        for x in(-.3,-.22):cyl(a*x,s*W*.41,h+.03,.016,.05,'x','white',10,cx=True)
    tube([(a*.86,0,h*1.6),(a*.62,.02,h*1.25)],.005,'gun');cyl(a*.6,0,h*1.18,.022,.025,'z','gun',12);[cyl(a*x,y*W,h,.012,.035,'z','b2',10) for x,y in((-.62,.2),(-.7,-.18),(.2,.28),(.22,-.28))]
def gunT(x,z,s=1,n=1,rz=0,tm=False,el=4):
    def f():
        cyl(0,0,-.0,.062,.02,'z','gun',18);plan([(.075,.025),(.03,.055),(-.05,.055),(-.075,.03)],.015,.075,'team' if tm else 'b',top=.76,bev=.006)
        for i in range(n):barrel(.05,(i-(n-1)/2)*.034,.046,.19,.009,brake=0,el=el,sleeve=False)
    xf(f,Matrix.Translation((x,0,z))@Matrix.Rotation(math.radians(rz),4,'Z')@Matrix.Scale(s,4))
def mast(x,z,h=.22):
    for s in(-1,1):tube([(x-.03,s*.03,z),(x,0,z+h*.8)],.006,'steel')
    tube([(x+.03,0,z),(x,0,z+h)],.007,'steel');tube([(x,-.06,z+h*.62),(x,.06,z+h*.62)],.005,'steel');box(x,0,z+h*.78,.02,.12,.035,'gun',.003);ball(x,0,z+h,.012,'red',seg=8)
def bridge(x,z,sx,sy,h,m='b'):
    plan([(sx/2,sy*.3),(sx*.36,sy/2),(-sx/2,sy/2)],z,z+h,m,top=.92,bev=.006);plan([(sx/2*1.0,sy*.3),(sx*.36,sy/2*1.01),(-sx*.1,sy/2*1.01)],z+h*.58,z+h*.8,'glass',top=.985,bev=0);both(lambda s:tube([(-sx/2+x,s*sy*.44,z+h+.03),(x+sx*.3,s*sy*.42,z+h+.03)],.003,'steel'))
    for o in CUR_last(2+2)[:2]:o.data.transform(Matrix.Translation((x,0,0)))
def CUR_last(n):return kit.CUR[-n:]
def funnel(x,y,z,h=.12,r=.035):cyl(x,y,z,r*1.15,h,'z','b2',16,r2=r);cyl(x,y,z+h*.62,r*1.06,h*.2,'z','team',16);cyl(x,y,z+h-.002,r*.8,.006,'z','dark',14)
def rails(L,W,h):both(lambda s:tube([(-L*.48,s*W*.42,h+.035),(-L*.2,s*W*.475,h+.035),(L*.15,s*W*.47,h+.04)],.003,'steel'))
@unit
def boat(T,B):
    h=shipL(.95,.27,.1);shipD(0.95,0.27,h);bridge(.0,h,.24,.16,.1);both(lambda s:(box(-.0,s*.135,.045,.4,.008,.04,'team',.002),cyl(-.28,s*.09,h+.03,.028,.26,'x','b2',12,bev=.006)));mast(-.06,h+.1,.16);box(-.4,0,h,.1,.18,.05,'b2',.01);T_(T);gunT(.24,h+.02,.8,2,tm=True);return dict(sea=1,s=.95,piv=(.24,0))
@unit
def dest(T,B):
    h=shipL(1.35,.3);shipD(1.35,0.3,h);bridge(.12,h,.24,.2,.13);bridge(.08,h+.13,.13,.14,.07);box(-.2,0,h,.34,.17,.07,'b',.008);funnel(-.1,0,h+.07,.13,.045);funnel(-.27,0,h+.07,.11,.038);mast(.03,h+.2,.2);both(lambda s:(box(-.1,s*.152,.06,.6,.008,.045,'team',.002),xf(lambda:[cyl(-.06,(i-1)*.03,.02,.014,.17,'x','steel',10) for i in range(3)],Matrix.Translation((-.38,s*.1,h+.01))@Matrix.Rotation(s*.5,4,'Z'))));rails(1.35,.3,h);gunT(-.52,h+.01,.95,2,180);cyl(-.44,0,h,.05,.004,'z','crane',18);T_(T);gunT(.39,h+.035,1.1,2,tm=True);return dict(sea=1,s=1.0,piv=(.39,0))
@unit
def frig(T,B):
    h=shipL(1.25,.28);shipD(1.25,0.28,h);bridge(.1,h,.26,.2,.12);box(-.16,0,h,.24,.2,.1,'b',.01);funnel(-.18,0,h+.1,.09,.045);cyl(.06,0,h+.12,.05,.06,'z','b2',16);ball(.06,0,h+.21,.055,'white');mast(-.03,h+.12,.2);box(-.45,0,h,.28,.24,.006,'b2',.002);tube([(-.45+math.cos(a*math.pi/10)*.08,math.sin(a*math.pi/10)*.08,h+.008) for a in range(20)],.005,'white',1,True);both(lambda s:(box(-.08,s*.143,.055,.5,.008,.045,'team',.002),));rails(1.25,.28,h);T_(T);cyl(.37,0,h+.03,.05,.05,'z','gun',16);both(lambda s:pod(.37,s*.06,h+.12,2,2,.017,.18,'b','red',el=20));box(.36,0,h+.07,.08,.06,.07,'team',.008);return dict(sea=1,s=1.0,piv=(.37,0))
@unit
def cruiser(T,B):
    h=shipL(1.65,.38,.14);shipD(1.65,0.38,h);gunT(.5,h+.045,1.5,3,tm=False,el=10);gunT(.29,h+.09,1.5,3,tm=True,el=10);cyl(.29,0,h,.09,.09,'z','b',18);gunT(-.5,h+.02,1.5,3,180,tm=True,el=10);bridge(.08,h,.24,.26,.16);bridge(.05,h+.16,.17,.18,.09);bridge(.02,h+.25,.1,.12,.06);box(-.2,0,h,.34,.22,.09,'b',.01);funnel(-.1,0,h+.09,.17,.055);funnel(-.27,0,h+.09,.15,.05);mast(-.01,h+.3,.2);both(lambda s:(box(-.1,s*.19,.065,.8,.008,.05,'team',.002),[xf(lambda:(ball(0,0,0,.035,'b',seg=12),both(lambda q:cyl(.02,q*.012,.012,.006,.08,'x','gun',8))),Matrix.Translation((x,s*.15,h+.03))@Matrix.Rotation(s*.9,4,'Z')) for x in(.0,-.14,-.28)]));rails(1.65,.38,h);return dict(sea=1,s=1.0)
@unit
def mship(T,B):
    h=shipL(1.75,.4,.15);shipD(1.75,0.4,h);bridge(-.02,h,.26,.28,.18);bridge(-.05,h+.18,.17,.18,.09);funnel(-.24,0,h,.24,.06);mast(-.1,h+.27,.22);box(.36,0,h+.02,.42,.26,.06,'b2',.008)
    for i in range(4):
        for s in(-1,1):box(.21+i*.1,s*.06,h+.08,.08,.09,.014,'team' if i in(1,2) else 'b',.004);cyl(.21+i*.1,s*.06,h+.094,.026,.004,'z','dark',12)
    box(-.5,0,h,.32,.28,.05,'b2',.008);both(lambda s:pod(-.48,s*.08,h+.13,1,2,.032,.34,'b','red',el=14));both(lambda s:box(-.1,s*.2,.07,.9,.008,.055,'team',.002));rails(1.75,.4,h);return dict(sea=1,s=1.0)
@unit
def sub(T,B):
    X=[(-.72,.012),(-.55,.06),(-.3,.1),(.3,.105),(.55,.085),(.68,.04),(.72,.012)];n=14;loft([(x,[(math.sin(k*math.pi/n)*r,.0-math.cos(k*math.pi/n)*r) for k in range(1,n)]) for x,r in X],'b2',.003);box(-.02,0,.095,.8,.07,.012,'st',.004)
    loft([(-.02,[(.02,.09),(.03,.1),(.025,.22),(.015,.225)]),(.12,[(.038,.09),(.042,.1),(.034,.22),(.02,.225)]),(.22,[(.01,.09),(.014,.1),(.012,.21),(.006,.215)])],'st',.006);box(.08,0,.222,.1,.045,.008,'team',.002);both(lambda s:(box(.1,s*.045,.13,.1,.006,.05,'team',.001),plan([(.14,s*.03),(.12,s*.14),(.07,s*.14),(.06,s*.03)],.17,.18,'st',mirror=False,bev=.002)));tube([(.06,0,.22),(.06,0,.36)],.006,'steel');tube([(.1,0,.22),(.1,0,.32)],.005,'gun');prof([(-.6,.0),(-.72,.14),(-.66,.14),(-.52,.05)],-.008,.008,'team',.002);return dict(sea=1,s=1.0)
@unit
def lst(T,B):
    """Landungsschiff: offene Ladewanne, Bugklappe, Brücke am Heck"""
    loft([(-.68,[(.18,-.05),(.21,0),(.23,.14)]),(.4,[(.18,-.05),(.21,0),(.23,.16)]),(.62,[(.14,-.02),(.17,.05),(.19,.2)])],'b',.008);box(.0,0,.13,1.0,.35,.04,'dark',0);both(lambda s:(box(.0,s*.205,.13,1.16,.045,.09,'b',.008),box(.0,s*.232,.06,.8,.008,.06,'team',.002),[box(-.4+i*.16,s*.18,.13,.02,.01,.08,'b2',0) for i in range(6)]));box(.0,0,.172,1.0,.34,.002,'deck',0);[box(-.42+i*.12,0,.174,.012,.32,.004,'b2',0) for i in range(8)]
    prof([(.58,.1),(.72,.24),(.7,.26),(.55,.13)],-.17,.17,'b2',.005);bridge(-.56,.16,.2,.34,.14);bridge(-.58,.3,.12,.2,.07);mast(-.62,.36,.16);both(lambda s:funnel(-.68,s*.14,.15,.12,.026));return dict(sea=1,s=1.0)
@unit
def rship(T,B):
    """Werkstattschiff mit zwei Kränen"""
    h=shipL(1.4,.38,.13);shipD(1.4,0.38,h);bridge(-.44,h,.24,.28,.18);funnel(-.6,0,h,.16,.045);mast(-.48,h+.18,.16);box(.05,0,h,.6,.26,.03,'b2',.006)
    for x,a in((.3,2.7),(-.16,.5)):
        cyl(x,0,h+.03,.05,.05,'z','gun',16);box(x,0,h+.08,.08,.08,.08,'crane',.008);xf(lambda:(both(lambda s:tube([(0,s*.02,0),(.34,s*.01,.18)],.009,'crane')),[tube([(q,-.02,q*.53),(q+.03,.02,q*.53+.02)],.004,'crane') for q in(.06,.12,.18,.24)],tube([(.34,0,.18),(.34,0,.05)],.004,'steel')),Matrix.Translation((x,0,h+.13))@Matrix.Rotation(a,4,'Z'))
    crate(.12,.07,h+.03,.12,.09,.07,'team');crate(.05,-.08,h+.03,.1,.08,.06,'b');both(lambda s:box(-.02,s*.19,.06,.7,.008,.05,'team',.002));box(.52,0,h+.03,.1,.03,.004,'red',0);box(.52,0,h+.03,.03,.1,.004,'red',0);rails(1.4,.38,h);return dict(sea=1,s=1.0)
STY.update(carr='N',hcar='N')
def island(x,y,z):
    def f():
        bridge(0,z,.34,.13,.13);bridge(.02,z+.13,.24,.11,.08);bridge(.03,z+.21,.14,.09,.05);funnel(-.12,0,z+.13,.12,.035);mast(-.0,z+.26,.2);ball(-.07,0,z+.26,.028,'white');box(0,0,z+.262,.09,.06,.01,'team',.002);box(.05,.0,z+.05,.2,.134,.035,'team',.002)
        both(lambda s:[box(-.13+i*.05,s*.067,z+.03,.02,.006,.02,'lit',0) for i in range(3)])
    xf(f,Matrix.Translation((x,y,0)))
def ring(x,y,z,r,m='white',w=.006):tube([(x+math.cos(a*math.pi/14)*r,y+math.sin(a*math.pi/14)*r,z) for a in range(28)],w,m,1,True)
@unit
def carr(T,B):
    """Flugzeugträger: Schrägdeck, Katapulte, Fangseile, Insel an Steuerbord"""
    L,W=2.7,.5;h=shipL(L,W,.2);shipD(L,W,h,3);z=.27
    D=[(1.28,.1),(1.2,.18),(.55,.24),(.34,.37),(-.62,.37),(-.86,.27),(-1.3,.25),(-1.3,-.25),(-.3,-.26),(-.24,-.36),(.42,-.36),(.52,-.24),(1.2,-.16),(1.28,-.1)]
    plan(D,z-.05,z,'deck',mirror=False,bev=.006);plan([(x*.97,y*.9) for x,y in D],z-.12,z-.05,'b2',mirror=False,bev=.006)
    e=z+.001
    for k in range(13):box(-1.1+k*.185,.085+k*.0,e,.09,.012,.002,'white',0)
    M=Matrix.Translation((-.25,.12,0))@Matrix.Rotation(math.radians(8),4,'Z')
    xf(lambda:(box(0,.115,e,2.0,.01,.003,'crane',0),box(0,-.115,e,2.0,.01,.003,'crane',0)),M);both(lambda s:box(.78,s*.06,e,.75,.008,.002,'dark',0));[box(-.98+i*.09,.05,e,.006,.36,.003,'steel',0) for i in range(4)]
    for x,y in((.34,-.27),(-.62,-.2)):box(x,y,e,.22,.15,.003,'b2',0);box(x,y,e+.001,.19,.12,.003,'b',0)
    box(1.14,0,e,.03,.2,.002,'team',0);box(-1.22,0,e,.05,.42,.002,'team',0);[box(.98-k*.05,-.0+(k-1)*.0,e,.02,.1,.002,'white',0) for k in range(2)]
    island(-.12,-.29,z);both(lambda s:([xf(lambda:(ball(0,0,0,.03,'b',seg=12),both(lambda q:cyl(.02,q*.011,.01,.005,.07,'x','gun',8))),Matrix.Translation((x,s*.28,z-.02))@Matrix.Rotation(s*1.3,4,'Z')) for x in(-1.12,.72)],box(-.7,s*.235,.09,.9,.014,.06,'team',.002)))
    [box(-.42-k*.07,-.31,e,.05,.035,.03,m,.005) for k,m in enumerate(('crane','b','red'))];return dict(sea=1,s=1.0,px=104,SZ=420)
@unit
def hcar(T,B):
    """Helikopterträger: durchgehendes Deck mit fünf Landekreisen"""
    L,W=2.1,.5;h=shipL(L,W,.19);shipD(L,W,h,2);z=.25;D=[(.99,.12),(.9,.23),(-.98,.29),(-1.02,.25),(-1.02,-.25),(-.98,-.29),(.9,-.23),(.99,-.12)]
    plan(D,z-.05,z,'deck',mirror=False,bev=.006);plan([(x*.96,y*.88) for x,y in D],z-.12,z-.05,'b2',mirror=False,bev=.006);e=z+.002
    for i,x in enumerate((.68,.3,-.08,-.46,-.82)):
        ring(x,.06,e,.135);ring(x,.06,e,.03,'team',.005)
        for q in(-1,1):box(x,.06+q*.035,e,.09,.012,.002,'white',0)
        box(x,.06,e,.012,.07,.002,'white',0)
    box(0,.245,e,1.85,.01,.002,'crane',0);box(.93,.0,e,.03,.26,.002,'team',0);box(-.99,0,e,.03,.46,.002,'team',0);island(.02,-.21,z);[box(-.36-k*.08,-.22,e,.06,.045,.035,m,.005) for k,m in enumerate(('b','crane','red','b'))]
    both(lambda s:(box(-.1,s*.245,.08,1.2,.014,.06,'team',.002),xf(lambda:pod(0,0,0,2,2,.013,.1,'b','white',el=16),Matrix.Translation((.82 if s>0 else -.86,s*.2,z+.05))@Matrix.Rotation(s*.7,4,'Z'))));prof([(-1.0,.02),(-1.06,.05),(-1.06,.16),(-1.0,.18)],-.16,.16,'gun',.004);return dict(sea=1,s=1.0,px=112,SZ=380)
