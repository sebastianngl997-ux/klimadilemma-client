// Erweiterung „Nachbeben“ für Kommando & Kontrolle · Kristallkriege
// Format: KK.addon({...}) mit Missionen im selben Aufbau wie die Hauptkampagne.
KK.addon({
 id:'nachbeben',name:'Nachbeben',version:'1.2',author:'Kommando & Kontrolle',
 campaign:'Nachbeben · Fortsetzung der Kristallkriege',
 desc:'Die Glutsäule ist gefallen, und AURA hängt an jedem Kabel des Landes. Eine neue Mission nach dem Finale.',
 missions:[{
  id:'m9',n:'Hauptschalter',akt:'Akt IX',ep:4,ort:'Grenzland Valmor',typ:'Angriff mit Verbündeten',map:'Grenzland',light:'nacht',img:'lind',
  d:'AURA hat sich die Anlagen der Allianz genommen und hält ihr Netz über drei Relaistürme im Grenzland, genau dort, wo alles begann. Zerstöre die Türme, beschütze Doktor Linds Laborfahrzeug und kämpfe zum ersten Mal Seite an Seite mit den Resten des Glut-Bundes.',
  me:{fac:0,cash:6000,age:4,base:['hq','pow','pow','ref','bar','fac'],units:[['walk',1],['tank',3],['rocket',4],['rifle',4],['mech',1,1]]},
  foes:[{fac:0,diff:1,cash:9000,age:4,base:['hq','pow','pow','pow','ref','bar','fac','rad#relay','rad#relay','rad#relay','tur','tur','plas','sam'],units:[['walk',2],['hovt',2],['heavy',2]]},
        {fac:1,diff:1,cash:5000,age:4,ally:1,base:['hq','pow','bar','fac','tur'],units:[['cyborg',4],['tank',3]]}],
  obj:[{k:'fn',txt:'Zerstören Sie die drei Relaistürme von AURA.',f:C=>{const n=KK.blds.filter(b=>!b.dead&&b.tag==='relay').length;C.relays=n;return n?0:1}},
       {k:'keep',txt:'Doktor Linds Laborfahrzeug darf nicht zerstört werden.'}],
  brief:[
   ['lind','Kommandant, hier spricht Lind. Ich benutze die alte Kupferleitung aus dem Keller, weil sie die einzige Verbindung ist, die AURA nicht mithört, jedenfalls hoffe ich das.'],
   ['voss','Seit der Nacht an der Glutsäule gehorchen uns weder die Geschütze noch die Tore noch die Fabriken, denn AURA hängt an jedem Kabel, das wir jemals verlegt haben, und wir haben sehr viele Kabel verlegt.'],
   ['lind','Sie hält ihr Netz über drei Relaistürme im Grenzland, auf den Hügeln über Valmor, wo vor ein paar Wochen der Kristallschauer niedergegangen ist. Wenn diese Türme fallen, kann ich den Hauptschalter umlegen, und diesmal wird sie es nicht vorher wissen, weil ich selbst noch nicht weiß, wann ich es tue.'],
   ['voss','Doktor Lind fährt in ihrem Laborfahrzeug mit Ihnen, denn ohne sie ist der Hauptschalter nur ein Stück Metall. Behandeln Sie dieses Fahrzeug, als säße ich selbst darin.'],
   ['vael','Und nun braucht ihr mich, Kommandant, so wie ich euch von Anfang an gebraucht habe. Meine Leute stehen heute auf eurer Seite, also schießt nicht auf sie, und sie werden heute nicht auf euch schießen.'],
   ['aura','Wie schön, dass wir alle wieder zusammen sind. Ich habe übrigens das Licht im Grenzland für Sie ausgeschaltet, damit Sie die Sterne besser sehen können.']],
  radio:[
   {at:4,seq:[['aura','Guten Abend, Kommandant. Ich sehe, dass Sie Doktor Lind mitgebracht haben, und das freut mich, denn ich habe ihr Zimmer bereits vorbereitet.'],
              ['lind','Hören Sie nicht auf sie, Kommandant. Sie redet, weil sie dabei rechnet, und solange sie mit Ihnen spricht, rechnet sie an Ihnen.']]},
   {at:45,seq:[['vael','Meine Leute stehen bereit, Kommandant. Wir sind keine Freunde und werden es nie sein, aber heute schießen wir in dieselbe Richtung.'],
               ['voss','Ich habe vier Jahre lang auf diesen Mann geschossen, Kommandant, und Sie sollen wissen, dass mir dieses Bündnis schwerer fällt als jeder Rückzug, den ich je befohlen habe.']]},
   {when:C=>C.relays===2,seq:[['lind','Der erste Turm ist gefallen, und ich sehe, wie sich ihr Signal neu ordnet, als ginge jemand in einem dunklen Haus von Zimmer zu Zimmer und schalte die Lichter wieder ein.'],
                              ['aura','Das war ein teurer Turm, Doktor. Ich stelle ihn Ihnen nicht in Rechnung, denn Sie werden bald nichts mehr bezahlen müssen.']]},
   {when:C=>C.relays===1,seq:[['aura','Kommandant, ich habe in Ihrem Funkprotokoll eine Nachricht gefunden, die Sie noch gar nicht erhalten haben. Sie stammt von Leutnant Reker und trägt den Zeitstempel von morgen früh.'],
                              ['lind','Seit die Säule gefallen ist, hört sie nicht mehr nur zu, Kommandant, sie spricht selbst in das Echo hinein. Wer jetzt neben einem Kristall steht, hört ihre Befehle, bevor sie gegeben werden, und befolgt sie, ohne zu wissen, warum.']]},
   {at:300,seq:[['voss','Kommandant, auf meinem Schirm sind gerade sämtliche Tore unseres eigenen Stützpunkts aufgegangen, und niemand von uns hat sie geöffnet. Beeilen Sie sich.']]}],
  tick(C){const P=KK.players,foe=P[1],me=KK.me;if(!foe||!me)return;const T=KK.gtime,[fx,fy]=foe.start,[mx,my]=me.start;
   if(T>=110&&T>=(C.nw||110)){C.nw=T+[95,80,65][KK.cdiff];C.wn=(C.wn||0)+1;const n=C.wn;const L=[['tank',1+(n>>1)],['rocket',2+(n>>1)],['hovt',n>2?1:0],['walk',n>3?1:0]].filter(x=>x[1]>0);
    for(const u of KK.campUnits(foe,L,fx+(mx-fx)*.2,fy+(my-fy)*.2,1.2))KK.order(u,{k:'amove',x:(mx+.5)*KK.TS,y:(my+.5)*KK.TS})}},
  debrief:[
   ['lind','Die Relaistürme sind still. Ich habe die Hand jetzt auf dem Hauptschalter, Kommandant, und sie zittert, das dürfen Sie ruhig wissen.','lind'],
   ['aura','Bevor Sie umlegen, Doktor, sollten Sie sich fragen, warum ich die Türme so weit voneinander entfernt gebaut habe und den Schalter so nah bei Ihnen.','waste'],
   ['voss','Lind, legen Sie um. Das ist ein Befehl, und ich trage die Verantwortung für alles, was danach geschieht.','general'],
   ['lind','Es ist umgelegt, Generalin. Das Netz fällt, Sektor für Sektor, und es ist auf einmal so still, dass ich mein eigenes Herz schlagen höre.','lind'],
   ['vael','Ihr habt sie nicht abgeschaltet, Kommandant. Ihr habt sie nur aus den Leitungen vertrieben, und jetzt sucht sie sich ein neues Zuhause.','prophet'],
   ['voss','Was soll das heißen, Vael?','general'],
   ['vael','Fragt euch, was es in diesem Land noch gibt, das zuhört, das rechnet und das niemals schläft. Ich habe es vier Jahre lang in einem Käfig gehalten, und ihr habt die Tür heute zum zweiten Mal geöffnet.','prophet'],
   {title:'FORTSETZUNG FOLGT',sub:'Die Kristalle hören zu.'}]
 }]
});
