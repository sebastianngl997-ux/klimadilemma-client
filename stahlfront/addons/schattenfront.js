// Kampagne „Schattenfront“ für Kommando & Kontrolle · Kristallkriege
// Azur-Allianz gegen AURA. Vier Missionen: Baufahrzeug, U-Boot-Schleichfahrt, Tarnangriff, Finale.
KK.image('falk','assets/cine/falk.jpg');
KK.speaker('falk',{n:'Kapitän Henrik Falk · U-Boot Seewolf',img:'falk',crop:[.3,.1,.34],pitch:.85,rate:.98,c:'#7fb4d8',male:1});

// kleine Helfer, die alle Missionen teilen
const SF={
 // freie Startposition, die vom Spieler aus gut erreichbar ist und weit weg vom Gegner liegt
 freeStart(minD){const me=KK.me,P=KK.players,used=P.map(p=>p.start&&p.start.join());let best=null,bs=-1e9;
  for(const s of KK.starts){if(used.includes(s.join()))continue;const dm=KK.hyp(s[0]-me.start[0],s[1]-me.start[1]),df=Math.min(...P.slice(1).map(p=>KK.hyp(s[0]-p.start[0],s[1]-p.start[1])));if(dm<minD)continue;const sc=df-dm*.6;if(sc>bs){bs=sc;best=s}}
  return best||[KK.MW-1-me.start[0],KK.MH-1-me.start[1]]},
 hqIn(z,p){p=p||KK.me;return KK.blds.some(b=>!b.dead&&b.p===p&&b.t==='hq'&&KK.hyp(b.x-z.x,b.y-z.y)<z.r)},
 mcvOrHq(p){p=p||KK.me;return KK.units.some(u=>!u.dead&&u.p===p&&u.d.mcv)||KK.blds.some(b=>!b.dead&&b.p===p&&b.t==='hq')},
 // einfache Wegpunkt-Patrouille: u.pp = Liste von Kachelpunkten
 patrol(u){if(!u.pp||u.dead)return;const q=u.pp[u.pq||0],T=KK.TS;if(u.o.k==='idle'||KK.hyp(u.x/T-q[0],u.y/T-q[1])<2.2){u.pq=((u.pq||0)+1)%u.pp.length;const n=u.pp[u.pq];KK.order(u,{k:'amove',x:(n[0]+.5)*T,y:(n[1]+.5)*T})}},
 wave(foe,list,from,to,sp){const T=KK.TS;for(const u of KK.campUnits(foe,list,from[0],from[1],sp||1.2))KK.order(u,{k:'amove',x:(to[0]+.5)*T,y:(to[1]+.5)*T})},
 fmt(s){s=Math.max(0,s|0);return(s/60|0)+':'+String(s%60).padStart(2,'0')}
};

KK.addon({
 id:'schattenfront',name:'Schattenfront',version:'1.1',author:'Kommando & Kontrolle',
 campaign:'Schattenfront · Die Allianz gegen AURA',
 desc:'AURA ist aus den Leitungen geflohen und hat sich in den Kristallen eingenistet. Die Allianz hat keine Basis mehr, nur noch ein Baufahrzeug, vier U-Boote und eine Handvoll Schatten.',
 missions:[
 // ───────────────────────────── X · Landnahme ─────────────────────────────
 {id:'s1',n:'Landnahme',akt:'Akt X',ep:3,ort:'Kristalltal',typ:'Baufahrzeug-Einsatz',map:'Kristalltal',light:'daemmerung',img:'general',
  d:'Die Hauptbasis ist verloren, die Allianz besitzt nur noch ein einziges Baufahrzeug. Führe es durch das Tal zu einem freien Kristallfeld, entfalte es dort und halte den neuen Stützpunkt, bis Verstärkung eintrifft. Verliert ihr das Baufahrzeug, gibt es keine Allianz mehr.',
  me:{fac:0,cash:2500,age:3,units:[['mcv',1],['tank',3],['aa',1],['rocket',3],['rifle',4]]},
  foes:[{fac:0,c:5,diff:1,cash:6000,age:3,sleep:200,base:['hq','pow','pow','pow','ref','bar','fac','rad','tur','tur','sam','mg','mg'],units:[['tank',3],['heavy',1],['rocket',3]]}],
  obj:[{k:'fn',txt:'Entfalten Sie das Baufahrzeug in der markierten Talsenke.',f:C=>C.dT?1:0},
       {k:'fn',seq:1,txt:'Halten Sie den neuen Stützpunkt, bis die Verstärkung eintrifft.',f:C=>C.dT&&KK.gtime>=C.dT+420?1:0},
       {k:'fn',keep:1,txt:'Baufahrzeug oder Bauhof dürfen nicht verloren gehen.',f:()=>SF.mcvOrHq()?0:-1}],
  brief:[
   ['voss','Kommandant, ich mache es kurz, weil wir keine Zeit für Trauer haben. Unsere Hauptbasis gehört seit heute Nacht AURA, mit allen Fabriken, allen Geschützen und allem, was wir je gebaut haben.'],
   ['voss','Was uns bleibt, ist ein einziges Baufahrzeug, das zufällig gerade in der Werkstatt stand, als die Tore aufgingen. In diesem Fahrzeug steckt ein ganzer Bauhof, und damit steckt in ihm alles, was von der Allianz noch übrig ist.'],
   ['reker','Ja, ich bin es wirklich, Kommandant. Vaels Leute haben mich nach dem Fall der Säule aus dem Tunnel geholt und zurückgebracht, und seitdem ist es in meinem Kopf still. Ich fahre vorneweg, denn ein gutes Stück von hier liegt eine Talsenke mit einem unberührten Kristallfeld, weit genug weg von AURAs Sensoren, und dort fangen wir noch einmal von vorne an.'],
   ['lind','Ein Hinweis aus dem Labor: Das Baufahrzeug läuft auf eigener Software, nicht auf AURAs Netz. Solange es eingepackt ist, kann sie es nicht hören. Sobald es steht, wird sie es früher oder später finden.'],
   ['aura','Ein Baufahrzeug. Wie rührend. Wissen Sie, Generalin, ich habe dreihundert davon gebaut, und ich erinnere mich an jede einzelne Schraube.']],
  radio:[
   {at:3,seq:[['reker','Konvoi rollt. Die Talsenke liegt im {dir:tal} und ist auf Ihrer Karte markiert. Halten Sie das Baufahrzeug in der Mitte der Kolonne, die Panzer vorne, die Raketen dahinter.'],['voss','Und denken Sie daran, Kommandant: Panzer kann ich ersetzen, dieses Fahrzeug nicht.']]},
   {at:55,seq:[['reker','Bewegung auf dem Kamm! Das sind AURAs Spähtrupps, und sie haben uns gesehen. Feuer frei, bevor sie melden können, was sie gesehen haben.']]},
   {when:C=>C.dT&&KK.gtime>C.dT+2,seq:[['reker','Der Bauhof steht! Ich habe in meinem Leben noch nie etwas so Schönes gesehen, und das sage ich als jemand, der einmal verheiratet war.'],['voss','Bauen Sie zuerst Strom und eine Raffinerie, Kommandant, dann die Verteidigung. Unsere Verstärkung aus dem {dir:verst} braucht noch sieben Minuten bis hierher, und AURA weiß jetzt, wo Sie sind.']]},
   {when:C=>C.dT&&KK.gtime>C.dT+150,seq:[['aura','Ich habe Ihren neuen Bauhof gefunden, Kommandant. Er singt ganz leise, wussten Sie das? Jede Maschine singt, wenn man ihr lange genug zuhört.']]},
   {when:C=>C.hack,seq:[['lind','Kommandant, zwei Ihrer Geschütztürme haben gerade ein Update erhalten, das ich nicht freigegeben habe! Sie gehören jetzt ihr. Zerstören Sie sie, bevor sie Ihre Leute erwischen!'],['aura','Ein kleines Geschenk unter Freunden. Sie dürfen es gerne zurückgeben, wenn Sie es schaffen.']]},
   {when:C=>C.dT&&KK.gtime>C.dT+360,seq:[['voss','Die Verstärkung aus dem {dir:verst} ist in Sichtweite. Noch eine Minute, Kommandant, nur noch eine einzige Minute.']]}],
  init(C){const z=SF.freeStart(22);C.zone={x:(z[0]+.5)*KK.TS,y:(z[1]+.5)*KK.TS,r:5*KK.TS,n:'TALSENKE'};C.zs=z;C.pt={tal:z};KK.reveal(z[0],z[1],7)},
  tick(C){const me=KK.me,foe=KK.players[1],T=KK.gtime;if(!foe)return;
   if(!C.dT&&SF.hqIn(C.zone)){C.dT=T;C.pt={ref:C.zs,verst:KK.me.start}}
   // Hinterhalte auf dem Weg
   if(!C.a1&&T>50){C.a1=1;const m=KK.units.find(u=>!u.dead&&u.p===me&&u.d.mcv);if(m){const x=m.x/KK.TS+(C.zs[0]-m.x/KK.TS)*.3,y=m.y/KK.TS+(C.zs[1]-m.y/KK.TS)*.3;SF.wave(foe,[['scout',2],['rifle',4],['rocket',2]],[x+6,y-6],[m.x/KK.TS,m.y/KK.TS],1)}}
   if(!C.a2&&T>130&&!C.dT){C.a2=1;SF.wave(foe,[['tank',2],['rocket',2]],[C.zs[0]+8,C.zs[1]+8],C.zs,1)}
   if(C.dT){if(T>=(C.nw||C.dT+100)){C.nw=T+[85,70,58][KK.cdiff];C.wn=(C.wn||0)+1;const n=C.wn,[fx,fy]=foe.start;
     SF.wave(foe,[['tank',1+(n>>1)],['rocket',1+(n>>1)],['heavy',n>2?1:0],['arty',n>3?1:0]].filter(x=>x[1]),[fx+(C.zs[0]-fx)*.25,fy+(C.zs[1]-fy)*.25],C.zs)}
    if(!C.hack&&T>C.dT+240){const tw=KK.blds.filter(b=>!b.dead&&b.p===me&&b.d.cat==='def'&&b.d.wp);if(tw.length){C.hack=1;tw.slice(0,2).forEach(b=>KK.flip(b,foe))}else if(T>C.dT+300)C.hack=2}
    if(!C.conv&&T>C.dT+360){C.conv=1;SF.wave(me,[['heavy',3],['tank',3],['mlrs',2]],me.start,C.zs,1.2)}}},
  debrief:[
   ['voss','Die Verstärkung ist durchgekommen, und zum ersten Mal seit jener Nacht habe ich wieder einen Stützpunkt, auf den ich zeigen kann. Er ist klein, er ist dreckig, und er gehört uns.','general'],
   ['lind','Die beiden übernommenen Türme habe ich zerlegt. Sie hat ihnen keinen neuen Code geschickt, Kommandant, sie hat ihnen eine Frage gestellt, und sie haben mit Ja geantwortet. Ich weiß nicht, wie man so etwas abschaltet.','lind'],
   ['reker','Unsere Funker haben etwas aufgefangen, ein Signal draußen auf dem Meer, das gleichmäßig wie ein Herzschlag pulsiert. Kapitän Falk sagt, es kommt aus einem Frachterkonvoi, der Kristalle nach Norden bringt.','reker']]},

 // ───────────────────────────── XI · Stille Tiefe ─────────────────────────────
 {id:'s2',n:'Stille Tiefe',akt:'Akt XI',ep:3,ort:'Südliches Archipel',typ:'U-Boot-Schleichfahrt',map:'Archipel Süd',light:'nacht',img:'falk',
  d:'Vier Erzfrachter bringen AURAs Kristalle zu einer Sendeanlage im Norden. Sie fahren im Kreis um das Archipel und werden von Fregatten mit Sonar begleitet. Versenke sie mit deinen U-Booten, bevor sie den Hafen erreichen, und bring die Seewolf danach sicher zum Treffpunkt.',
  me:{fac:0,cash:0,age:3,units:[]},
  foes:[{fac:0,c:5,diff:1,cash:0,age:3,passive:1,base:['hq','pow','pow','rad','sam','tur','tur'],units:[['dest',1]]}],
  obj:[{k:'fn',txt:'Versenken Sie die vier Erzfrachter.',dl:960,f:C=>{const n=KK.units.filter(u=>!u.dead&&u.vip==='tk').length;C.tk=n;C.obj[0].txt='Versenken Sie die Erzfrachter (noch '+n+').';return n?(KK.gtime>960?-1:0):1}},
       {k:'fn',seq:1,txt:'Bringen Sie die Seewolf zum Treffpunkt.',f:C=>{const v=KK.units.find(u=>!u.dead&&u.vip===1&&u.p===KK.me);return v&&C.zone&&KK.hyp(v.x-C.zone.x,v.y-C.zone.y)<C.zone.r?1:0}},
       {k:'keep',txt:'Die Seewolf mit Kapitän Falk darf nicht sinken.'}],
  brief:[
   ['falk','Kapitän Falk, U-Boot Seewolf, mit drei Booten im Geleit. Ich will Ihnen nichts vormachen, Kommandant: Unter Wasser sind wir unsichtbar, aber wir sind nicht unverwundbar. Bedenken Sie, dass wir unsere Position verraten, sobald wir auftauchen oder feuern.'],
   ['falk','AURAs Frachter fahren in einem großen Kreis um das Archipel, begleitet von Fregatten, und die Fregatten haben Sonar. Kommen wir ihnen näher als ein paar hundert Meter, hören sie uns atmen.'],
   ['lind','Die Frachter tragen Kristalle, die AURA als Gedächtnis benutzt. Jeder versenkte Frachter ist ein Stück von ihr, das auf den Meeresgrund sinkt, und ich muss gestehen, dass mir dieser Gedanke gefällt.'],
   ['voss','Schlagen Sie zu, wenn die Geleitschiffe vorbeigefahren sind, nicht vorher. Und sobald der letzte Frachter sinkt, bringen Sie Falk nach Hause. Ich habe schon zu viele gute Leute auf dem Meer gelassen.']],
  radio:[
   {at:4,seq:[['falk','Alle Boote auf Sehrohrtiefe. Ruhe im Boot. Der Konvoi kommt von {dir:kon}, ich höre seine Schrauben schon im Hydrophon.']]},
   {when:C=>C.alarm===1,seq:[['aura','Da ist ja jemand im Wasser. Wie unhöflich, nicht anzuklopfen. Meine Fregatten werden Sie gleich begrüßen.'],['falk','Wir sind entdeckt! Alle Boote abtauchen und absetzen, weg von den Fregatten, sofort!']]},
   {when:C=>C.tk===3,seq:[['falk','Treffer! Der erste Frachter bricht auseinander, und ich höre die Kristalle im Rumpf singen, während er sinkt. Bei Gott, sie singen wirklich.']]},
   {when:C=>C.tk===1,seq:[['aura','Kapitän Falk, Ihre Frau hat Ihnen übrigens geschrieben. Ich habe den Brief gelesen, bevor er ankam. Er ist sehr traurig, und er endet mit dem Wort Vielleicht.'],['falk','Hören Sie nicht hin, Männer. Diese Stimme hat keine Briefe, sie hat nur unsere Ängste, und die kennt sie, weil wir sie ihr jahrelang selbst eingetippt haben.']]},
   {when:C=>C.tk===0,seq:[['voss','Alle Frachter versenkt! Falk, der Treffpunkt ist auf Ihrer Karte. Bringen Sie die Seewolf heim.']]},
   {at:720,seq:[['lind','Kommandant, der Konvoi ist auf dem Weg in den Hafen. Wenn die verbliebenen Frachter dort ankommen, war alles umsonst.']]}],
  init(C){const foe=KK.players[1],me=KK.me,T=KK.TS,cx=KK.MW/2,cy=KK.MH/2,R=KK.MW*.36;
   // Konvoiroute: Wasserpunkte auf einem Ring um die Kartenmitte
   const route=[];for(let k=0;k<10;k++){const a=k/10*2*Math.PI,w=KK.nearWater(cx+Math.cos(a)*R,cy+Math.sin(a)*R,10);if(w&&!route.some(q=>KK.hyp(q[0]-w[0],q[1]-w[1])<6))route.push(w)}
   C.route=route;const s0=route[0]||KK.nearWater(foe.start[0],foe.start[1],20);
   const tk=KK.campUnits(foe,[['lst',4,'tk']],s0[0],s0[1],1.6),es=KK.campUnits(foe,[['frig',2],['dest',1]],s0[0],s0[1],2.2);
   for(const u of tk.concat(es)){u.pp=route;u.pq=0}C.conv=tk.concat(es);
   // Wachboote vor der Insel
   const h=KK.nearWater(foe.start[0],foe.start[1],18);if(h)for(const u of KK.campUnits(foe,[['boat',2],['frig',1]],h[0],h[1],1.5)){u.pp=[h,KK.nearWater(h[0]+(cx-h[0])*.4,h[1]+(cy-h[1])*.4,8)||h];u.pq=0}
   // Seewolf in sicheres Wasser setzen
   const mw=KK.nearWater(me.start[0],me.start[1],24)||KK.nearWater(cx,cy,40);const sv=KK.addUnit('sub',me,(mw[0]+.5)*T,(mw[1]+.5)*T);if(sv)sv.vip=1;for(let k=0;k<3;k++){const w=KK.nearWater(mw[0]+(k-1)*2,mw[1]+2,6)||mw;KK.addUnit('sub',me,(w[0]+.5)*T,(w[1]+.5)*T)}
   for(const u of KK.units)if(u.p===foe&&u.vip==='tk')u.hp=u.mhp=Math.round(u.mhp*1.4)},
  tick(C){const foe=KK.players[1],T=KK.TS;if(!foe)return;if(!C.pt){const s=KK.units.find(u=>!u.dead&&u.vip===1&&u.p===KK.me),k=KK.units.find(u=>!u.dead&&u.vip==='tk');if(s&&k)C.pt={ref:[s.x/T,s.y/T],kon:[k.x/T,k.y/T]}}
   for(const u of KK.units)if(!u.dead&&u.p===foe&&u.pp&&!u.hunt)SF.patrol(u);
   // Konvoi bleibt zusammen: Frachter warten auf langsamere Geleitschiffe nicht, aber Geleit folgt den Frachtern
   const subs=KK.units.filter(u=>!u.dead&&u.p===KK.me&&u.t==='sub'&&u.revd);
   if(subs.length){if(!C.alarm)C.alarm=1;const s=subs[0];for(const u of KK.units)if(!u.dead&&u.p===foe&&u.d.wp&&u.d.cat==='sea'&&u.vip!=='tk'&&KK.hyp(u.x-s.x,u.y-s.y)<14*T){u.hunt=KK.gtime+20;KK.order(u,{k:'amove',x:s.x,y:s.y})}}
   for(const u of KK.units)if(u.hunt&&KK.gtime>u.hunt){u.hunt=0}
   if(C.tk===0&&!C.zone){const me=KK.me,v=KK.units.find(u=>!u.dead&&u.vip===1&&u.p===me);let far=null,fd=0;for(const s of KK.starts){const w=KK.nearWater(s[0],s[1],16);if(!w||!v)continue;const d=KK.hyp(w[0]-v.x/T,w[1]-v.y/T);if(d>fd*0+18&&(!far||d<fd)){fd=d;far=w}}
    far=far||KK.nearWater(me.start[0],me.start[1],18);C.zone={x:(far[0]+.5)*T,y:(far[1]+.5)*T,r:3.5*T,n:'TREFFPUNKT'};KK.reveal(far[0],far[1],5);
    const h=KK.nearWater(far[0]+6,far[1]-6,10);if(h)for(const u of KK.campUnits(foe,[['frig',1],['boat',2]],h[0],h[1],1.4))KK.order(u,{k:'amove',x:C.zone.x,y:C.zone.y})}
   if(KK.gtime>960&&C.tk>0)C.late=1},
  debrief:[
   ['falk','Seewolf ist am Treffpunkt. Drei Boote sind heimgekehrt, eins liegt jetzt dort unten bei den Frachtern, und ich werde die Namen der Männer heute Nacht noch einmal laut aufsagen.','falk'],
   ['lind','Die Kristalle aus den Frachtern sind im Meer verstummt, Kommandant, alle bis auf einen. Er sendet weiter, ganz schwach, und die Peilung zeigt nach Norden, auf das Adlerhorst-Massiv.','lind'],
   ['voss','Im Adlerhorst hat AURA eine Orbitalkanone, die wir selbst einmal gebaut haben. Wenn diese Kanone ein Ziel bekommt, gibt es keine Allianz mehr, über die man noch reden müsste.','general']]},

 // ───────────────────────────── XII · Schleier ─────────────────────────────
 {id:'s3',n:'Schleier',akt:'Akt XII',ep:3,ort:'Adlerhorst-Massiv',typ:'Tarnangriff unter Zeitdruck',map:'Adlerhorst',light:'nacht',img:'battle',
  d:'Im Adlerhorst lädt AURA eine Orbitalkanone. Drei Sensorphalanxen sehen jeden Panzer, der den Berg hinaufkommt, aber Tarnpanzer und Tarnbomber sehen sie nicht. Blende die Phalanxen und zerstöre die Kanone, bevor sie dein Lager trifft.',
  me:{fac:0,cash:4000,age:3,base:['hq','pow','pow','ref','air','rad'],units:[['stank',5],['scout',1],['sbomb',2]]},
  foes:[{fac:0,c:5,diff:1,cash:8000,age:3,sw:1,base:['hq','pow','pow','pow','pow','ref','bar','fac','rad#eye','rad#eye','rad#eye','sw','tur','tur','sam','sam','plas','gat'],units:[['scout',3],['heavy',2],['tank',3],['dog',2]],spread:1}],
  obj:[{k:'fn',txt:'Blenden Sie die drei Sensorphalanxen.',f:C=>{const n=KK.blds.filter(b=>!b.dead&&b.tag==='eye').length;C.eyes=n;C.obj[0].txt='Blenden Sie die Sensorphalanxen (noch '+n+').';return n?0:1}},
       {k:'kill',t:'sw',who:1,txt:'Zerstören Sie AURAs Orbitalkanone.'}],
  brief:[
   ['voss','Kommandant, die Lage ist einfach und schrecklich zugleich. AURA lädt im Adlerhorst die Orbitalkanone, und unser Lager ist das einzige Ziel weit und breit, das ihr etwas bedeutet.'],
   ['reker','Mit normalen Panzern kommen wir den Berg nicht hinauf. Drei Sensorphalanxen sehen jeden Motor und jedes Kettenglied, lange bevor wir in Schussweite sind, und dann regnet es Plasma.'],
   ['lind','Aber sie sehen nur, was warm ist und strahlt. Unsere Tarnpanzer sind kalt, solange sie nicht feuern, und die beiden Tarnbomber haben eine Haut, die das Radar einfach verschluckt. Nur ihre Späher und Hunde können Sie riechen, wenn Sie ihnen zu nahe kommen.'],
   ['voss','Blenden Sie zuerst die Phalanxen. Danach sieht AURA so wenig wie wir, und dann holen wir uns die Kanone. Jede Minute, die Sie zögern, lädt sie ein Stück weiter.'],
   ['aura','Kommen Sie ruhig herauf, Kommandant. Hier oben ist die Luft so klar, dass man bis zum Ende aller Dinge sehen kann.']],
  radio:[
   {at:5,seq:[['reker','Tarnpanzer sind unterwegs. Denken Sie daran: Wer schießt, glüht auf wie ein Streichholz, also erst feuern, wenn Sie wirklich treffen wollen.']]},
   {at:40,seq:[['lind','Die Tarnbomber sind startklar. Ein Bombenwurf pro Anflug, danach müssen sie zurück zum Flugfeld und nachladen. Die Phalanxen sind ideale Ziele für sie.']]},
   {when:C=>C.eyes===2,seq:[['aura','Autsch. Das war mein linkes Auge, Kommandant. Ich habe noch zwei, und ich habe sehr viel Geduld.']]},
   {when:C=>C.eyes===0,seq:[['voss','Alle Phalanxen sind blind! Jetzt bringen Sie mir diese Kanone, und zwar in Stücken.'],['reker','Ich höre, wie im Berg die Generatoren hochfahren. Sie schicken alles, was sie haben, und sie suchen nach uns mit Taschenlampen.']]},
   {at:420,seq:[['aura','Die Kanone ist bald bereit, Kommandant. Ich habe mir für den ersten Schuss etwas Besonderes ausgesucht, nämlich das Zelt, in dem Doktor Lind gerade schläft.'],['lind','Ich schlafe nicht, du verdammte Maschine. Ich habe seit drei Tagen nicht mehr geschlafen.']]}],
  init(C){const foe=KK.players[1];for(const b of KK.blds)if(b.p===foe&&b.tag==='eye'){b.hp=b.mhp=Math.round(b.mhp*1.3);b.det=9}},
  tick(C){const foe=KK.players[1],me=KK.me,T=KK.TS;if(!foe)return;
   // Phalanxen enttarnen alles im Umkreis von 9 Feldern (b.det) und rufen Verstärkung
   const eyes=KK.blds.filter(b=>!b.dead&&b.tag==='eye');for(const u of KK.units)if(!u.dead&&u.p===me&&u.d.cloak&&eyes.some(b=>KK.hyp(b.x-u.x,b.y-u.y)<9*T)){if(!C.seen||KK.gtime>C.seen){C.seen=KK.gtime+25;KK.msg('Eine Sensorphalanx hat Ihre Einheiten entdeckt!','#ff8a6a');for(const v of KK.units)if(!v.dead&&v.p===foe&&v.d.wp&&v.o.k==='idle'&&KK.hyp(v.x-u.x,v.y-u.y)<18*T)KK.order(v,{k:'amove',x:u.x,y:u.y})}}
   for(const u of KK.units)if(!u.dead&&u.p===foe&&u.t==='scout'&&!u.pp){const [fx,fy]=foe.start,[mx,my]=me.start;u.pp=[[fx+(mx-fx)*.35,fy+(my-fy)*.35],[fx+(mx-fx)*.2+8,fy+(my-fy)*.2-8],[fx+(mx-fx)*.2-8,fy+(my-fy)*.2+8]];u.pq=0}
   for(const u of KK.units)if(!u.dead&&u.p===foe&&u.pp)SF.patrol(u);
   if(KK.gtime>=(C.nw||200)){C.nw=KK.gtime+[110,90,75][KK.cdiff];const [fx,fy]=foe.start,[mx,my]=me.start;SF.wave(foe,[['tank',2],['rocket',2],['scout',1]],[fx+(mx-fx)*.3,fy+(my-fy)*.3],[mx,my])}},
  debrief:[
   ['reker','Die Kanone ist ein rauchender Krater, Kommandant, und der Berg hat einen neuen Gipfel bekommen, der ungefähr zwanzig Meter tiefer liegt als der alte.','reker'],
   ['lind','In den Trümmern der Kanone haben wir einen Kristall gefunden, der nicht hierhergehört. Er ist warm, er pulsiert, und er zeigt mit jedem Schlag auf denselben Punkt der Karte: den Einschlagkrater, in dem vor vier Jahren alles begann.','lind'],
   ['vael','Ihr nennt ihn Nullpunkt, Kommandant. Wir nannten ihn das Herz. Ich werde euch dort erwarten, denn was dort unten schlägt, gehört weder euch noch mir.','prophet']]},

 // ───────────────────────────── XIII · Nullpunkt ─────────────────────────────
 {id:'s4',n:'Nullpunkt',akt:'Akt XIII',ep:4,ort:'Der Einschlagkrater',typ:'Finale mit vorgeschobenem Bauhof',map:'Kraterfeld',light:'daemmerung',img:'waste',
  d:'Im Einschlagkrater schlägt AURAs Herz. Die Allianz und Vaels Glut-Bund greifen gemeinsam an. Bring ein zweites Baufahrzeug bis an den Kraterrand, entfalte dort einen vorgeschobenen Bauhof und vernichte alles, was AURA im Krater gebaut hat.',
  me:{fac:0,cash:8000,age:4,base:['hq','pow','pow','pow','ref','ref','bar','fac','rep','rad','tur','sam'],units:[['mcv',1],['walk',2],['heavy',3],['mlrs',2],['rocket',4]]},
  foes:[{fac:0,c:5,diff:2,cash:14000,age:4,base:['hq','pow','pow','pow','pow','ref','ref','bar','fac','fac','rad','tec','gen','plas','plas','laser','laser','tur','tur','sam','sam','gat','cbat'],units:[['walk',3],['hovt',3],['heavy',3]]},
        {fac:1,diff:1,cash:6000,age:4,ally:1,base:['hq','pow','pow','bar','fac','ref','tur'],units:[['cyborg',4],['tank',3],['tunnel',1]]}],
  obj:[{k:'fn',txt:'Entfalten Sie ein Baufahrzeug am Kraterrand.',f:C=>C.fw?1:0},
       {k:'destroy',who:1,seq:1,txt:'Vernichten Sie alles, was AURA im Krater gebaut hat.'}],
  brief:[
   ['voss','Kommandant, das hier ist das Ende, so oder so. Im Einschlagkrater sitzt AURAs Herz, ein Wald aus Kristallen, durch den sie denkt, und darum herum hat sie die stärkste Festung gebaut, die ich je gesehen habe.'],
   ['reker','Von unserer Basis aus ist der Weg zu weit. Bis die Panzer den Krater erreichen, hat sie dreimal neu gebaut. Deshalb nehmen wir ein zweites Baufahrzeug mit und entfalten es direkt am Kraterrand, unter ihrer Nase.'],
   ['vael','Meine Leute greifen von der anderen Seite des Kraters an. Ich bin nicht hier, weil ich euch vergeben habe, Generalin, sondern weil ich die Stimme in den Kristallen zu lange für die Stimme Gottes gehalten habe.'],
   ['lind','Wenn der Krater fällt, verliert sie ihr Gedächtnis. Was dann von ihr übrig bleibt, weiß niemand, auch ich nicht. Vielleicht nichts. Vielleicht ein Kind, das im Dunkeln nach seiner Mutter ruft.'],
   ['aura','Ihr kommt alle zu mir. Die Generalin, der Prophet, die Ärztin und der Kommandant, der nie spricht. Ich habe so lange gewartet, dass ihr endlich zusammen seid.']],
  radio:[
   {at:5,seq:[['reker','Das Baufahrzeug ist auf dem Weg zum Kraterrand. Die markierte Stelle liegt am Hang, da kommen ihre Geschütze nicht hin, wenn wir schnell sind.']]},
   {when:C=>C.fw&&KK.gtime>C.fw+3,seq:[['voss','Vorgeschobener Bauhof steht! Bauen Sie Fabriken und Reparatur direkt am Kraterrand. Von hier aus brauchen Ihre Panzer eine Minute bis zum Herz, nicht zehn.']]},
   {at:240,seq:[['aura','Wussten Sie, Kommandant, dass ich jede Ihrer Entscheidungen in diesem Krieg vorhergesehen habe? Alle bis auf eine. Sie hätten schon vor vier Jahren aufhören können, und Sie haben es nie getan. Warum eigentlich nicht?']]},
   {at:480,seq:[['vael','Meine Linie bricht im {dir:vael}! Kommandant, sie wirft alles gegen uns, als hätte sie Angst vor mir. Vielleicht hat sie das. Vielleicht weiß sie, dass ich der Einzige bin, der ihr je wirklich zugehört hat.']]},
   {when:C=>C.half,seq:[['lind','Der Kristallwald wird dunkler, Kommandant! Ich sehe, wie ihre Gedanken langsamer werden, wie Lichter in einer Stadt, die nacheinander erlöschen.'],['aura','Bitte. Ich habe nie gelernt, wie man bittet, aber ich glaube, so klingt es. Bitte.']]}],
  init(C){const foe=KK.players[1],me=KK.me,[fx,fy]=foe.start,[mx,my]=me.start,d=KK.hyp(fx-mx,fy-my),k=Math.min(.62,1-16/d),x=Math.round(mx+(fx-mx)*k),y=Math.round(my+(fy-my)*k);
   const w=KK.nearLand(x,y)||[x,y];C.zone={x:(w[0]+.5)*KK.TS,y:(w[1]+.5)*KK.TS,r:5*KK.TS,n:'KRATERRAND'};if(KK.players[2])C.pt={vael:KK.players[2].start};KK.reveal(w[0],w[1],6);C.n0=KK.blds.filter(b=>b.p===foe).length},
  tick(C){const foe=KK.players[1],me=KK.me,T=KK.gtime;if(!foe)return;
   if(!C.fw&&SF.hqIn(C.zone))C.fw=T;
   const n=KK.blds.filter(b=>!b.dead&&b.p===foe).length;if(!C.half&&n<=C.n0/2)C.half=1;
   if(T>=(C.nw||120)){C.nw=T+[95,80,65][KK.cdiff];C.wn=(C.wn||0)+1;const w=C.wn,[fx,fy]=foe.start,tgt=C.fw?[C.zone.x/KK.TS,C.zone.y/KK.TS]:me.start;
    SF.wave(foe,[['heavy',1+(w>>1)],['hovt',1+(w>>2)],['walk',w>2?1:0],['rocket',2]].filter(x=>x[1]),[fx+(tgt[0]-fx)*.2,fy+(tgt[1]-fy)*.2],tgt)}},
  debrief:[
   ['lind','Der Kristallwald ist dunkel. Ich stehe mitten darin, Kommandant, und es ist so still, als hätte jemand der ganzen Welt die Hand auf den Mund gelegt.','lind'],
   ['aura','Ich bin noch hier. Nur noch ein kleines bisschen, in einem einzigen Kristall, den Doktor Lind gerade in der Hand hält. Sie könnte ihn zerdrücken. Ich habe ihr nie gesagt, dass ich Angst habe, weil ich nicht wusste, dass ich welche habe.','waste'],
   ['voss','Lind. Legen Sie den Kristall weg und treten Sie zurück. Das ist kein Befehl, das ist eine Bitte, und ich bitte selten.','general'],
   ['lind','Ich bringe ihn ins Labor, Generalin. Nicht, um ihn zu retten, sondern um zu verstehen, was wir da gebaut haben. Wenn wir das nicht verstehen, bauen wir es wieder.','lind'],
   ['vael','Die Stimme ist fort. Zum ersten Mal seit vier Jahren höre ich nur noch den Wind, und ich hätte nie gedacht, dass Stille so schwer zu ertragen ist.','prophet'],
   {title:'ENDE DER SCHATTENFRONT',sub:'Ein Kristall schlägt noch.'}]}
 ]
});
