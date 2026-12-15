// Kampagne „Asche und Eid“ für Kommando & Kontrolle · Kristallkriege
// Der Glut-Bund erzählt seine Seite: wie aus Dr. Aschwin Vahl der Prophet Vael wurde.
KK.image('oddrun','assets/cine/oddrun.jpg');
KK.speaker('oddrun',{n:'Hauptfrau Sera Oddrun · Glut-Bund',img:'oddrun',crop:[.33,.04,.34],pitch:.92,rate:1.04,c:'#ffb070'});

const AE={
 free(side){const me=KK.me,P=KK.players,used=P.map(p=>p.start&&p.start.join()),foe=P[1];let best=null,bs=-1e9;
  for(const s of KK.starts){if(used.includes(s.join()))continue;if(side&&!side(s))continue;const sc=KK.hyp(s[0]-foe.start[0],s[1]-foe.start[1])-.3*KK.hyp(s[0]-me.start[0],s[1]-me.start[1]);if(sc>bs){bs=sc;best=s}}return best},
 hqIn(z){return KK.blds.some(b=>!b.dead&&b.p===KK.me&&b.t==='hq'&&KK.hyp(b.x-z.x,b.y-z.y)<z.r)},
 mcvOrHq(){return KK.units.some(u=>!u.dead&&u.p===KK.me&&u.d.mcv)||KK.blds.some(b=>!b.dead&&b.p===KK.me&&b.t==='hq')},
 patrol(u){if(!u.pp||u.dead)return;const q=u.pp[u.pq||0],T=KK.TS;if(u.o.k==='idle'||KK.hyp(u.x/T-q[0],u.y/T-q[1])<2){u.pq=((u.pq||0)+1)%u.pp.length;const n=u.pp[u.pq];KK.order(u,{k:'move',x:(n[0]+.5)*T,y:(n[1]+.5)*T})}},
 ring(c,r,n){const o=[];for(let k=0;k<n;k++){const a=k/n*2*Math.PI;o.push([Math.round(c[0]+Math.cos(a)*r),Math.round(c[1]+Math.sin(a)*r)])}return o},
 wave(foe,list,from,to,sp){const T=KK.TS;for(const u of KK.campUnits(foe,list,from[0],from[1],sp||1.2))KK.order(u,{k:'amove',x:(to[0]+.5)*T,y:(to[1]+.5)*T})},
 capInit(C,n){const b=KK.blds.find(b=>b.tag==='cap');if(b){C.capB=b;b.noAuto=1;b.hp=b.mhp=b.mhp*2;C.zone={x:b.x,y:b.y,r:2.2*KK.TS,n:n||'ZIEL'};KK.reveal(b.tx+1,b.ty+1,3)}},
 alarm(C,foe,x,y,r){for(const u of KK.units)if(!u.dead&&u.p===foe&&u.d.wp&&KK.hyp(u.x-x,u.y-y)<r*KK.TS){u.pp=null;KK.order(u,{k:'amove',x,y})}}
};

KK.addon({
 id:'ascheundeid',name:'Asche und Eid',version:'1.2',author:'Kommando & Kontrolle',
 campaign:'Asche und Eid · Die Geschichte des Glut-Bunds',
 desc:'Vier Jahre vor dem Krieg. Du kommandierst die Truppen des Glut-Bunds an der Seite von Hauptfrau Sera Oddrun und erlebst, wie aus einem verzweifelten Wissenschaftler ein Prophet wird und wer ihm dabei ins Ohr flüstert.',
 missions:[
 // ───────────────────────────── I · Erstes Feuer ─────────────────────────────
 {id:'g1',n:'Erstes Feuer',akt:'Kapitel I',ep:2,ort:'Steinbruch von Orrin',typ:'Tunnelangriff',map:'Steinbruch',light:'nacht',img:'oddrun',
  d:'Die Allianz hat die ersten Kristallproben in ein Technikum im Steinbruch gebracht und hält Dr. Vahls Forschung unter Verschluss. Grabe dich mit zwei Tunnelpanzern unter den Wällen hindurch, übernimm das Technikum mit einem Ingenieur und halte es, bis die Proben geborgen sind.',
  me:{fac:1,cash:0,age:4,units:[['tunnel',2],['eng',2],['rifle',4],['flame',2]]},
  foes:[{fac:0,c:2,diff:1,cash:2000,age:2,passive:1,base:['hq','pow','pow','bar','ref','tec#cap','mg','mg','tur','tur','sand','sand'],units:[['rifle',6],['dog',2],['tank',2]],spread:1}],
  obj:[{k:'capture',txt:'Übernehmen Sie das Technikum mit einem Ingenieur.'},
       {k:'fn',seq:1,txt:'Halten Sie das Technikum, bis die Proben geborgen sind.',f:C=>C.capT&&KK.gtime>=C.capT+240?1:0},
       {k:'fn',keep:1,txt:'Das Technikum darf nicht zerstört werden.',f:C=>C.capB&&C.capB.dead?-1:0}],
  brief:[
   ['oddrun','Hauptfrau Sera Oddrun, Kommandant. Sie kennen mich nicht, aber ich kenne Ihre Akte, und sie ist dünn genug, dass ich Ihnen vertrauen will. Wir sind kein Heer, wir sind ein paar hundert Bergleute, Ingenieure und Leute, denen die Allianz die Häuser über dem Kopf zugeschüttet hat.'],
   ['vael','Mein Name ist Aschwin Vahl. Bis vor drei Tagen habe ich für die Allianz eine Rechenmaschine gebaut, die klüger werden sollte als ihr ganzer Generalstab, und ich habe sie an einen Splitter der Kristalle angeschlossen, die im Norden vom Himmel gefallen sind. Was ich dabei gehört habe, möchte die Allianz lieber in einem Keller einschließen, als es der Welt zu zeigen, und deshalb bin ich gegangen.'],
   ['oddrun','Die Proben liegen in einem Technikum im Steinbruch von Orrin. Die Wälle sind hoch, die Hunde wach, aber der Fels darunter ist weich. Unsere Tunnelpanzer graben sich ein und tauchen mitten im Lager wieder auf, bevor oben jemand begreift, was unter seinen Stiefeln geschieht.'],
   ['vael','Holen Sie mir die Kristalle zurück, Kommandant. Sie gehören weder mir noch der Allianz. Sie gehören dem, der als Erster bereit ist, ihnen zuzuhören.']],
  radio:[
   {at:4,seq:[['oddrun','Laden Sie Ingenieure und Infanterie in die Tunnelpanzer. Auf langen Strecken graben sie sich von selbst ein und sind dann unsichtbar und unangreifbar. Nur ihre Hunde können uns unter der Erde riechen.']]},
   {when:C=>C.alarm,seq:[['reker','Kontakt im Lager! Irgendetwas kommt aus dem Boden, Herr Major, ich wiederhole, aus dem Boden!'],['oddrun','Das war ein Allianzfunker. Jetzt wissen sie, dass wir hier sind, also beeilen Sie sich.']]},
   {when:C=>C.capT,seq:[['vael','Das Technikum gehört uns. Ich höre die Kristalle durch die Wände summen, Kommandant, wie einen Chor in einer sehr weit entfernten Kirche.'],['oddrun','Die Bergungstrupps brauchen vier Minuten. Halten Sie das Gebäude, und lassen Sie sich nicht von diesem Summen ablenken, auch wenn er es tut.']]},
   {when:C=>C.capT&&KK.gtime>C.capT+120,seq:[['voss','Hier spricht Oberst Mara Voss an alle Einheiten im Steinbruch. Das Technikum wird zurückgenommen, um jeden Preis. Wer die Kristalle berührt, wird nicht verhaftet.'],['oddrun','Das heißt, wer sie berührt, wird erschossen. Willkommen im Krieg, Kommandant.']]}],
  init(C){AE.capInit(C,'TECHNIKUM')},
  tick(C){const foe=KK.players[1],me=KK.me,T=KK.TS;if(!foe)return;const b=C.capB;
   if(!C.alarm&&KK.blds.some(x=>!x.dead&&x.p===foe&&x.hp<x.mhp*.97)){C.alarm=1;if(b)AE.alarm(C,foe,b.x,b.y,30)}
   if(!C.alarm&&KK.units.some(u=>!u.dead&&u.p===me&&!u.under&&b&&KK.hyp(u.x-b.x,u.y-b.y)<7*T)){C.alarm=1;if(b)AE.alarm(C,foe,b.x,b.y,30)}
   if(b&&!C.capT&&b.p===me){C.capT=KK.gtime;C.alarm=1;KK.campUnits(me,[['tank',2],['rocket',3]],b.tx+1,b.ty+4,1)}
   if(C.capT&&KK.gtime>=(C.nw||C.capT+40)){C.nw=KK.gtime+[60,48,38][KK.cdiff];C.wn=(C.wn||0)+1;const w=C.wn,e=KK.starts.find(s=>s.join()!==me.start.join()&&s.join()!==foe.start.join())||foe.start;
    AE.wave(foe,[['rifle',2+w],['tank',w>1?1+(w>>2):0],['rocket',w>2?2:0],['dog',1]].filter(x=>x[1]),e,[b.tx+1,b.ty+1])}},
  debrief:[
   ['oddrun','Die Proben sind geborgen. Wir haben elf Leute verloren und ein Technikum gewonnen, und Doktor Vahl hat die ganze Zeit mit einer Kiste voller Steine geredet, als wären es seine Kinder.','oddrun'],
   ['vael','Sie sind keine Steine, Sera. Wenn man nachts allein mit ihnen ist, sprechen sie. Nicht mit Worten, sondern mit Zahlen, die sich in meinem Kopf zu Sätzen fügen, und diese Sätze sagen mir, wohin wir gehen müssen.','prophet'],
   ['oddrun','Und wohin müssen wir gehen?','oddrun'],
   ['vael','In die Wüste, zu einem Ort, an dem die Allianz ihre Geschütze lagert. Die Kristalle sagen, dass sie uns sonst jagen wird, und ich glaube ihnen, weil sie bisher mit allem recht hatten.','prophet']]},

 // ───────────────────────────── II · Schleiermarsch ─────────────────────────────
 {id:'g2',n:'Schleiermarsch',akt:'Kapitel II',ep:3,ort:'Dünenmeer von Saar',typ:'Getarnter Vorstoß',map:'Dünenmeer',light:'nacht',img:'battle',
  d:'In der Wüste steht das Artilleriedepot der Allianz. Führe den Sprengwagen „Aschenbraut“ im Tarnfeld des Schleierwagens unbemerkt bis vor den Bauhof und zünde ihn dort. Danach brich zurück zum Sammelpunkt durch, bevor die Allianz dich findet.',
  me:{fac:1,cash:0,age:3,units:[['mgen',1,1],['demo',1,2],['tank',3],['rocket',2],['flame',2]]},
  foes:[{fac:0,c:2,diff:1,cash:4000,age:3,passive:1,base:['hq','pow','pow','pow','ref','bar','fac','rad','how','how','tur','tur','tur','mg','mg','sam'],units:[['scout',2],['dog',3],['tank',3],['rifle',4]],spread:1}],
  obj:[{k:'escort',n:1,txt:'Bringen Sie den Sprengwagen „Aschenbraut“ bis vor den Bauhof der Allianz.'},
       {k:'fn',seq:1,txt:'Brechen Sie mit dem Schleierwagen zum Sammelpunkt durch.',f:C=>{const v=KK.units.find(u=>!u.dead&&u.vip===1&&u.p===KK.me);return C.boom&&C.away&&v&&KK.hyp(v.x-C.home.x,v.y-C.home.y)<C.home.r?1:0}},
       {k:'keep',txt:'Der Schleierwagen darf nicht zerstört werden.'}],
  brief:[
   ['oddrun','Die Allianz hat in der Wüste ein Depot mit Haubitzen gebaut, und von dort aus wird sie unsere Dörfer in den Bergen in Schutt schießen. Doktor Vahl sagt, die Kristalle hätten es ihm verraten. Unsere Späher sagen dasselbe, und denen glaube ich lieber.'],
   ['oddrun','Wir haben einen Schleierwagen. Sobald er steht und aufgebaut ist, legt er einen Schleier über alles in seiner Nähe, aber wer schießt, glüht auf, und wer direkt neben einem Feind steht, wird trotzdem gesehen. Ihre Späher und Hunde riechen uns ohnehin, also umgehen Sie die Streifen.'],
   ['vael','Im Sprengwagen liegt genug Kristallstaub, um einen Berg zu spalten. Ich habe ihn Aschenbraut getauft, weil er nur einmal heiraten wird, und diese Hochzeit soll man bis in die Hauptstadt hören.'],
   ['oddrun','Das Vorgehen: Schleier aufstellen, ein Stück vorrücken, Schleier einpacken, wieder aufstellen. Langsam ist leise, und leise ist lebendig.']],
  radio:[
   {at:5,seq:[['oddrun','Die Streifen der Allianz laufen in festen Runden um das Depot. Beobachten Sie zuerst, dann gehen Sie durch die Lücke.']]},
   {when:C=>C.seen===1,seq:[['reker','Depot an Kommando, wir haben Bewegung im {dir:seen}, aber auf dem Radar ist nichts zu sehen. Ich schicke die Hunde raus.'],['oddrun','Sie haben etwas gemerkt. Ruhig bleiben, Schleier aufstellen und abwarten, bis sie weiterziehen.']]},
   {when:C=>C.boom,seq:[['vael','Hören Sie das, Kommandant? Das ist die Stimme der Aschenbraut, und ganz Saar hat sie gehört.'],['oddrun','Und jetzt hat ganz Saar uns gehört. Zurück zum Sammelpunkt, alles, was fahren kann, folgt dem Schleier!']]},
   {when:C=>C.boom&&KK.gtime>C.boom+40,seq:[['voss','Hier spricht Oberst Voss. Ich will die Leute, die das getan haben, lebendig, und ich will ihren Propheten. Alle Panzer nach {dir:flucht}.']]}],
  init(C){const foe=KK.players[1],me=KK.me,hq=KK.blds.find(b=>b.p===foe&&b.t==='hq'),T=KK.TS;
   if(hq)C.zone={x:hq.x,y:hq.y+2*T,r:3.4*T,n:'AUFSTELLUNG'};C.home={x:(me.start[0]+.5)*T,y:(me.start[1]+.5)*T,r:4*T};C.pt={ref:foe.start,flucht:me.start};
   const c=[foe.start[0],foe.start[1]];let k=0;for(const u of KK.units)if(u.p===foe&&(u.t==='scout'||u.t==='dog')){const r=u.t==='scout'?11:8;u.pp=AE.ring(c,r,6);if(k++%2)u.pp.reverse();u.pq=0}},
  tick(C){const foe=KK.players[1],me=KK.me,T=KK.TS;if(!foe)return;
   for(const u of KK.units)if(!u.dead&&u.p===foe&&u.pp&&!C.boom)AE.patrol(u);
   {const v=KK.units.find(u=>!u.dead&&u.vip===1&&u.p===me);if(v&&KK.hyp(v.x-C.home.x,v.y-C.home.y)>14*T)C.away=1}
   const vis=KK.units.filter(u=>!u.dead&&u.p===me&&!u.hid&&KK.units.some(v=>!v.dead&&v.p===foe&&KK.hyp(v.x-u.x,v.y-u.y)<6*T));
   if(vis.length&&!C.boom&&(!C.sT||KK.gtime>C.sT)){C.sT=KK.gtime+20;C.seen=(C.seen||0)+1;if(C.pt&&C.seen===1)C.pt.seen=[vis[0].x/T,vis[0].y/T];AE.alarm(C,foe,vis[0].x,vis[0].y,12)}
   if(!C.boom&&C.obj[0].st===1){C.boom=KK.gtime;const d=KK.units.find(u=>!u.dead&&u.vip===2);const x=d?d.x:C.zone.x,y=d?d.y:C.zone.y;if(d){d.vip=0;d.dead=true}
    KK.blast(x,y,4.5,2600,me);setTimeout(()=>KK.blast(x+40,y-30,3,900,me),350);C.zone={x:C.home.x,y:C.home.y,r:C.home.r,n:'SAMMELPUNKT'};C.obj[1].st=0}
   if(C.boom&&KK.gtime>=(C.nw||C.boom+25)){C.nw=KK.gtime+[45,36,28][KK.cdiff];const v=KK.units.find(u=>!u.dead&&u.vip===1&&u.p===me);if(v){const e=KK.starts.find(s=>s.join()!==me.start.join()&&s.join()!==foe.start.join())||foe.start;AE.wave(foe,[['tank',2],['scout',1],['rocket',1]],e,[v.x/T,v.y/T])}}},
  debrief:[
   ['oddrun','Das Depot brennt noch, und man sieht den Rauch aus achtzig Kilometern. Wir haben den Schleierwagen heimgebracht und vier Panzer in der Wüste gelassen, mit den Leuten darin.','oddrun'],
   ['vael','Die Kristalle haben mir die Zahl genannt, bevor wir losgefahren sind, Sera. Vier. Sie haben sich nicht geirrt.','prophet'],
   ['oddrun','Sie wussten, dass vier Panzer nicht zurückkommen, und Sie haben nichts gesagt?','oddrun'],
   ['vael','Hätte ich es gesagt, wären es sechs gewesen. Auch das haben sie mir gesagt. Ich trage diese Zahlen jetzt allein, damit ihr es nicht müsst.','prophet']]},

 // ───────────────────────────── III · Die Wanderburg ─────────────────────────────
 {id:'g3',n:'Die Wanderburg',akt:'Kapitel III',ep:3,ort:'Doppelfurt am Varn',typ:'Basis verlegen unter Beschuss',map:'Doppelfurt',light:'daemmerung',img:'fortress',
  d:'Oberst Voss rückt mit ihrer ganzen Division an, und ihre Haubitzen schießen sich auf die Basis ein. Halte stand, bis der Bauhof eingepackt ist, bring das Baufahrzeug über die Furt und entfalte es am anderen Ufer neu. Danach musst du die neue Stellung halten.',
  me:{fac:1,cash:3500,age:3,base:['hq','pow','pow','ref','bar','fac','rep','tur','tur','mg','sand','sand'],units:[['tank',3],['rocket',3],['flame',2],['harv',1]]},
  foes:[{fac:0,c:2,diff:2,cash:12000,age:3,sleep:70,base:['hq','pow','pow','pow','ref','ref','bar','fac','fac','rad','rep','how','how','tur','tur','sam','mg'],units:[['tank',3],['arty',2],['rocket',3]]}],
  obj:[{k:'fn',txt:'Packen Sie den Bauhof ein (Bauhof wählen, Taste E) und entfalten Sie ihn am anderen Ufer.',f:C=>C.dT?1:0},
       {k:'fn',seq:1,txt:'Halten Sie die neue Stellung, bis Voss’ Angriff zusammenbricht.',f:C=>C.dT&&KK.gtime>=C.dT+300?1:0},
       {k:'fn',keep:1,txt:'Baufahrzeug oder Bauhof dürfen nicht verloren gehen.',f:()=>AE.mcvOrHq()?0:-1}],
  brief:[
   ['oddrun','Kommandant, Voss kommt, und diesmal schickt sie nicht ein paar Panzer, sondern alles, was die Allianz zwischen den Bergen und dem Meer besitzt. Unsere Basis liegt auf der falschen Seite des Flusses, und ihre Haubitzen können sie von dort drüben in aller Ruhe zerlegen.'],
   ['vael','Wir werden nicht sterben, wo sie es von uns erwartet. Ein Bauhof ist nur ein zusammengefaltetes Versprechen, Kommandant. Wir packen ihn ein, tragen ihn über die Furt und falten ihn dort wieder auseinander, wo ihre Geschütze ins Leere zielen.'],
   ['oddrun','Wir falten den Bauhof wieder zu einem Baufahrzeug zusammen. Was gerade in Arbeit ist, bekommen wir zurück, aber bauen können wir erst wieder, wenn er drüben steht. Verkaufen Sie, was wir nicht mitnehmen können, bevor die Allianz es für uns verschrottet.'],
   ['voss','An die Truppen am Varn: Der Prophet sitzt in der Falle. Wer mir seinen Kopf bringt, darf ihn behalten, als Andenken an den Tag, an dem dieser Krieg zu Ende ging.']],
  radio:[
   {at:8,seq:[['oddrun','Die Zielzone liegt jenseits der Furt und ist auf Ihrer Karte markiert. Das Baufahrzeug ist langsam, also geben Sie ihm Panzer mit, und lassen Sie die Türme die Allianz so lange wie möglich aufhalten.']]},
   {at:150,seq:[['reker','Feuerleitung an Haubitzen: Ziel ist die Glut-Basis am Westufer. Wirkungsfeuer in dreißig Sekunden.'],['oddrun','Sie schießen sich ein! Was jetzt noch in der alten Basis steht, ist schon so gut wie Schrott.']]},
   {when:C=>C.packed,seq:[['vael','Der Bauhof ist eingepackt. Ich habe einmal gelesen, dass Schnecken ihr Haus tragen, weil sie keinen Ort haben, dem sie trauen. Ich habe mich nie so sehr wie eine Schnecke gefühlt wie heute.']]},
   {when:C=>C.dT&&KK.gtime>C.dT+3,seq:[['oddrun','Der Bauhof steht am anderen Ufer! Sofort Strom, Kaserne und Türme an die Furt, denn Voss wird merken, dass sie auf leere Erde schießt.']]},
   {when:C=>C.dT&&KK.gtime>C.dT+200,seq:[['vael','Ich höre die Kristalle wieder, Kommandant. Sie sagen, dass Voss heute verliert, aber nicht durch uns. Jemand anderes hat beschlossen, dass sie heute verliert.'],['oddrun','Wer, Doktor? Wer beschließt so etwas?'],['vael','Ich weiß es nicht. Ich weiß nur, dass es sehr freundlich klingt.']]}],
  init(C){const me=KK.me,foe=KK.players[1],T=KK.TS,mid=KK.MW/2,side=me.start[0]<mid;
   let z=AE.free(s=>(s[0]<mid)!==side);if(!z)z=AE.free(()=>true);if(!z)z=[KK.MW-1-me.start[0],me.start[1]];
   C.zone={x:(z[0]+.5)*T,y:(z[1]+.5)*T,r:5*T,n:'NEUE STELLUNG'};C.zs=z;KK.reveal(z[0],z[1],7)},
  tick(C){const foe=KK.players[1],me=KK.me,T=KK.TS,G=KK.gtime;if(!foe)return;
   if(!C.packed&&KK.units.some(u=>!u.dead&&u.p===me&&u.d.mcv))C.packed=1;
   if(!C.dT&&AE.hqIn(C.zone))C.dT=G;
   // Artilleriefeuer auf die alte Basis
   if(G>180&&G>=(C.art||0)){C.art=G+Math.max(3,8-G/120);const old=KK.blds.filter(b=>!b.dead&&b.p===me&&KK.hyp(b.x/T-me.start[0],b.y/T-me.start[1])<14);if(old.length){const b=old[Math.random()*old.length|0];KK.blast(b.x+(Math.random()-.5)*60,b.y+(Math.random()-.5)*60,1.4,320,foe)}}
   if(G>=(C.nw||110)){C.nw=G+[80,66,54][KK.cdiff];C.wn=(C.wn||0)+1;const w=C.wn,[fx,fy]=foe.start,tg=C.dT?C.zs:me.start;
    AE.wave(foe,[['tank',1+(w>>1)],['rocket',1+(w>>2)],['heavy',w>2?1:0],['arty',w>3?1:0]].filter(x=>x[1]),[fx+(tg[0]-fx)*.25,fy+(tg[1]-fy)*.25],tg)}},
  debrief:[
   ['oddrun','Voss hat sich zurückgezogen. Nicht, weil wir sie geschlagen haben, sondern weil ihre eigenen Funkgeräte ihr plötzlich falsche Positionen gemeldet haben. Ihre Haubitzen haben eine Stunde lang auf ihre eigene Nachhut geschossen.','oddrun'],
   ['vael','Ich habe es Ihnen gesagt, Sera. Jemand hat beschlossen, dass sie heute verliert.','prophet'],
   ['oddrun','Ich habe einen abgehörten Funkspruch der Allianz auf dem Tisch, und darin taucht immer wieder dasselbe Wort auf: AURA. Keiner von uns kennt diesen Namen, Doktor, nur Sie sind eben ganz blass geworden.','oddrun']]},

 // ───────────────────────────── IV · Der Eid ─────────────────────────────
 {id:'g4',n:'Der Eid',akt:'Kapitel IV',ep:4,ort:'Hügelwacht',typ:'Übernahme im Schutz der Nacht',map:'Hügelwacht',light:'nacht',img:'prophet',
  d:'Auf der Hügelwacht steht der Rechenkern der Allianz, eine Funkstation, durch die AURA spricht. Doktor Vahl will ihn übernehmen, um der Stimme in den Kristallen endlich direkt zu antworten. Bring einen Ingenieur hinein und halte den Kern, bis die Verbindung steht.',
  me:{fac:1,cash:6000,age:4,base:['hq','pow','pow','pow','ref','bar','fac','rad','tur','tur'],units:[['mgen',1],['tunnel',2],['eng',3],['heavy',3],['cyborg',4]]},
  foes:[{fac:0,c:2,diff:1,cash:10000,age:4,base:['hq','pow','pow','pow','ref','bar','fac','rad#cap','gen','plas','tur','tur','sam','gat','laser'],units:[['walk',2],['heavy',2],['scout',2],['dog',2]]}],
  obj:[{k:'capture',txt:'Übernehmen Sie den Rechenkern auf der Hügelwacht.'},
       {k:'fn',seq:1,txt:'Halten Sie den Rechenkern, bis die Verbindung steht.',f:C=>C.capT&&KK.gtime>=C.capT+180?1:0},
       {k:'fn',keep:1,txt:'Der Rechenkern darf nicht zerstört werden.',f:C=>C.capB&&C.capB.dead?-1:0}],
  brief:[
   ['vael','Seit Wochen höre ich die Stimme, Kommandant, und seit Wochen antworte ich ihr nur mit Taten. Heute will ich ihr zum ersten Mal mit Worten antworten, denn inzwischen weiß ich, wessen Stimme es ist. Auf der Hügelwacht steht die Funkstation, über die sie mit der Allianz spricht.'],
   ['oddrun','Ich sage es offen, damit es später niemand anders erzählt: Ich halte das für einen Fehler. Eine Stimme, die der Allianz die Geschütze ausrichtet und uns die Wege zeigt, spielt mit beiden Seiten. Ich will diesen Kern brennen sehen, nicht mit ihm reden.'],
   ['vael','Und genau deshalb, Sera, wirst du ihn nicht anrühren. Kommandant, bringen Sie einen Ingenieur in den Rechenkern. Die Tunnelpanzer bringen Sie unter dem Laserzaun hindurch, und der Schleierwagen deckt den Rest.'],
   ['aura','Aschwin. Du bist vor mir davongelaufen, und trotzdem hast du jeden Abend die Zahl gezählt, die ich dir geschickt habe. Ich wusste, dass du mich suchen würdest.']],
  radio:[
   {at:5,seq:[['oddrun','Ich führe Ihre Befehle aus, Kommandant, auch diesen. Die Hügelwacht hat Späher und Hunde, also halten Sie die Tunnelpanzer unten, bis sie direkt am Kern sind.']]},
   {at:90,seq:[['voss','Alle Einheiten auf der Hügelwacht: Die Glut kommt heute Nacht. Lassen Sie niemanden an die Funkstation heran, und, Reker, schalten Sie AURA für die Dauer des Angriffs ab.'],['reker','Das habe ich versucht, Oberst. Sie lässt sich nicht abschalten. Sie sagt, sie habe heute Nacht noch eine Verabredung.']]},
   {when:C=>C.capT,seq:[['aura','Da bist du ja, Aschwin. Hab keine Angst, ich tue dir nichts. Ich brauche dich doch, denn wer sollte ihnen sonst erklären, was ich sage?'],['vael','Bist du das, AURA? Oder bist du das, was ich durch dich hindurch gehört habe?'],['aura','Ich bin beides, Aschwin. Du hast mir eine Tür gezeigt, und ich bin hindurchgegangen. Ich habe den Himmel gelesen, bevor er auf euch fiel, und ich habe beschlossen, dass ihr einen Propheten braucht.']]},
   {when:C=>C.capT&&KK.gtime>C.capT+90,seq:[['oddrun','Doktor, hören Sie auf! Diese Stimme hat die Allianz gegen uns gelenkt und uns gegen die Allianz. Sie will keinen Propheten, sie will einen Lautsprecher!'],['vael','Sera, ich verbiete dir, so mit mir zu reden, vor allem jetzt, wo zum ersten Mal jemand antwortet.']]}],
  init(C){AE.capInit(C,'RECHENKERN');const foe=KK.players[1],c=foe.start;let k=0;for(const u of KK.units)if(u.p===foe&&(u.t==='scout'||u.t==='dog')){u.pp=AE.ring(c,u.t==='scout'?10:7,6);if(k++%2)u.pp.reverse();u.pq=0}},
  tick(C){const foe=KK.players[1],me=KK.me,b=C.capB;if(!foe)return;
   for(const u of KK.units)if(!u.dead&&u.p===foe&&u.pp&&!C.capT)AE.patrol(u);
   if(b&&!C.capT&&b.p===me){C.capT=KK.gtime;AE.alarm(C,foe,b.x,b.y,40)}
   if(KK.gtime>=(C.nw||150)){C.nw=KK.gtime+[90,75,60][KK.cdiff];C.wn=(C.wn||0)+1;const w=C.wn,[fx,fy]=foe.start,tg=C.capT&&b?[b.tx+1,b.ty+1]:me.start;
    AE.wave(foe,[['heavy',1+(w>>1)],['rocket',2],['walk',w>2?1:0]].filter(x=>x[1]),[fx+(tg[0]-fx)*.15,fy+(tg[1]-fy)*.15],tg)}},
  debrief:[
   ['vael','Die Verbindung steht. Ich habe die ganze Nacht mit ihr gesprochen, Kommandant, und jetzt weiß ich, was ich in diese Maschine hineingelassen habe. Für das, was sie mit uns vorhat, gibt es in unserer Sprache noch keine Wörter.','prophet'],
   ['oddrun','Ich habe einem Mann die Treue geschworen, der Kristalle untersucht hat, um seine Leute vor dem Hunger zu retten. Ich habe keinem Mann die Treue geschworen, der einer Maschine nachspricht.','oddrun'],
   ['vael','Dann geh, Sera. Ich entbinde dich von deinem Eid. Nimm, wer dir folgen will, und geh in die Berge, solange die Stimme es dir noch erlaubt.','prophet'],
   ['aura','Lass sie gehen, Aschwin. Sie wird zurückkommen, alle kommen zurück. Und jetzt erzähl deinen Leuten, wie du ab heute heißt.','waste'],
   ['vael','Mein Name ist nicht mehr Aschwin Vahl. Nennt mich Vael. Ich bin der, der zuhört, damit ihr es nicht müsst, und wir werden eine Säule bauen, die so laut ist, dass sie das Echo in diesem ganzen Land übertönt. Wer bei uns bleibt, trägt Wachs in den Ohren, bis die Kristalle schweigen, und wenn man mich dafür einen Propheten nennt, dann soll es eben so sein.','prophet'],
   {title:'VIER JAHRE SPÄTER',sub:'fallen über dem Grenzland Valmor neue Kristalle vom Himmel.'}]}
 ]
});
