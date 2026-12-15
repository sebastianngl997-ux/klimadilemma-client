// Koop-Kampagne „Schulterschluss“ für Kommando & Kontrolle · Kristallkriege
// Zwei Spieler auf derselben Seite (Mehrspieler-Lobby: „Koop-Kampagne zu zweit“) oder allein mit KI-Partner.
// Spieler 1 führt die Azur-Gruppe „Anker“, Spieler 2 die Glut-Gruppe „Zunder“. Jeder darf nur einen Teil bauen:
// Geld überweisen (💰), Einheiten übergeben (⇄) und beim Partner bauen gehören zum Spiel.
KK.image('oddrun','assets/cine/oddrun.jpg');
KK.speaker('oddrun',{n:'Hauptfrau Sera Oddrun · Glut-Bund',img:'oddrun',crop:[.33,.04,.34],pitch:.92,rate:1.04,c:'#ffb070'});

// Allein gespielt: Der KI-Partner kann sich nicht absprechen. Deshalb entfallen die Bauverbote des Menschen,
// und der KI-Partner bekommt einen kleinen Zuschuss, damit er ohne Absprache mithalten kann.
function solo(C,zu){const P=KK.players[0],Q=KK.players[1];if(!Q||!Q.ai)return false;if(!C.soloSet){C.soloSet=1;P.ban=null;KK.msg('Allein gespielt: Dein KI-Partner übernimmt Zunder. Deine Bauverbote entfallen.','#9fd0ff')}
 if(KK.gtime>=(C.stip||0)){C.stip=KK.gtime+10;Q.cr+=zu}return true}
const near=(a,b,r)=>KK.hyp(a.x-b.x,a.y-b.y)<r*KK.TS;

KK.addon({
 id:'schulterschluss',name:'Schulterschluss',version:'1.0',author:'Kommando & Kontrolle',
 campaign:'Schulterschluss · Koop-Kampagne für zwei',
 desc:'Azur und Glut-Bund kämpfen Seite an Seite gegen AURA. Zu zweit über die Mehrspieler-Lobby, allein mit KI-Partner.',
 missions:[
 {id:'k1',coop:1,shareBuild:1,n:'Zwei Ufer',akt:'Koop I',ep:2,ort:'Furt bei Valmor',typ:'Koop · Geld gegen Schutz',map:'Zwei Ufer',light:'tag',img:'oddrun',
  d:'Anker hat Raffinerie und Panzerwerk, aber keine Kaserne und keinen einzigen Turm. Zunder hat Infanterie und Türme, aber kein Geld. Wer zusammenlegt, überlebt. Spieler 1 führt Anker (Azur), Spieler 2 führt Zunder (Glut).',
  me:{fac:0,cash:5000,age:2,role:'Anker: Wirtschaft und Panzer',ban:['bar','mg','tur','sam','rkt','flamt','mort','gat','plas','laser','how','cbat'],base:['hq','pow','ref','fac'],units:[['tank',3]]},
  me2:{fac:1,c:1,cash:3000,age:2,role:'Zunder: Infanterie und Verteidigung',ban:['ref','fac','harv'],base:['hq','pow','bar'],units:[['rifle',4],['rocket',3]]},
  foes:[{fac:0,c:5,diff:1,cash:7000,age:2,sleep:170,base:['hq','pow','pow','ref','bar','fac','rad','tur','tur','mg','mg'],units:[['tank',3],['rifle',4]]}],
  obj:[
   {k:'fn',txt:'Zunder errichtet zwei Abwehrtürme an der Raffinerie von Anker.',f:C=>{const P=KK.players[0],r=KK.blds.find(b=>!b.dead&&b.p===P&&b.t==='ref');if(!r)return 0;const n=KK.blds.filter(b=>!b.dead&&(b.p===P||b.p===P.mate)&&b.d.cat==='def'&&b.d.wp&&b.build>=1&&near(b,r,10)).length;return n>=2?1:0}},
   {k:'fn',txt:'Anker überweist Zunder insgesamt 2000 Credits (💰-Knopf oben).',f:C=>(KK.players[0].gaveSum||0)>=2000?1:0},
   {k:'destroy',who:2,seq:1,txt:'Vernichten Sie gemeinsam den Stützpunkt, den AURA am anderen Ufer hält.'}],
  brief:[
   ['reker','Hier Reker. Ich sage es, wie es ist: Wir stehen mit drei Panzern und einer Raffinerie an diesem Fluss, und die Kaserne, die wir hatten, gehört seit gestern Nacht AURA.'],
   ['oddrun','Und hier Oddrun. Wir dagegen haben Leute und Türme, nur kein Geld, um auch nur einen davon aufzustellen. Ihr habt also, was uns fehlt, und wir haben, was euch fehlt.'],
   ['reker','Mir gefällt das nicht, Hauptfrau. Vor einem Monat hätte ich auf Sie geschossen.'],
   ['oddrun','Vor einem Monat hätte ich zurückgeschossen. Heute stelle ich Ihnen meine Türme vor die Raffinerie, und Sie bezahlen sie. So einfach ist das.'],
   ['aura','Wie rührend. Zwei Gruppen, die sich nicht trauen, teilen sich ein Konto. Ich werde beobachten, wer zuerst aufhört zu zahlen.']],
  radio:[
   {at:6,seq:[['reker','Anker an Zunder, wir haben die Raffinerie am Laufen. Sagen Sie mir, wie viel Sie brauchen, und ich sage Ihnen, wie viel ich habe.'],['oddrun','Zunder an Anker, verstanden. Fürs Erste reichen tausend, danach sehen wir weiter.'],['oddrun','Und passen Sie auf Ihr Panzerwerk auf, Reker, denn meine schweren Kanonentürme lassen sich nur mit Ihren Teilen bauen, und solange es steht, stelle ich Ihnen welche vor die Tür.']]},
   {on:0,seq:[['oddrun','Die Türme stehen, Reker. Sie decken jetzt Ihre Raffinerie, und ich habe sie mit Ihrem Geld bezahlt, was mir übrigens eine gewisse Freude bereitet hat.']]},
   {on:1,seq:[['reker','Zweitausend sind überwiesen, Hauptfrau. Ich gehe davon aus, dass Sie keine Quittung ausstellen.'],['oddrun','Beim Glut-Bund stellen wir Quittungen nur für Verräter aus. Seien Sie froh, dass Sie keine bekommen.']]},
   {at:150,seq:[['aura','Darf ich fragen, Leutnant, wer von Ihnen beiden die Raffinerie verteidigt, wenn die Hauptfrau gerade woanders hinsieht? Ich frage für einen Freund.']]},
   {at:200,seq:[['oddrun','Bewegung am anderen Ufer! Panzer und Infanterie kommen aus {dir:foe}. Reker, halten Sie Ihre Panzer hinter meinen Türmen.']]},
   {at:420,seq:[['reker','Wenn wir den Stützpunkt drüben nicht bald ausräuchern, schickt AURA uns jede Welle doppelt. Ich schlage vor, meine Panzer vorne und Ihre Raketenschützen dahinter.'],['oddrun','Endlich ein Plan, bei dem ich nicht bezahlen muss.']]}],
  tick(C){solo(C,150)},
  debrief:[
   ['oddrun','Das war ordentliche Arbeit, Reker, und ich gebe zu, dass ich nicht damit gerechnet habe, dass Sie wirklich bezahlen.'],
   ['reker','Ich auch nicht. Aber AURA hat die ganze Zeit darauf gewartet, dass einer von uns aufhört, und das allein war Grund genug, weiterzumachen.']]},

 {id:'k2',coop:1,shareBuild:0,n:'Blindflug',akt:'Koop II',ep:3,ort:'Kraterfeld Nord',typ:'Koop · Auge und Faust',map:'Kraterfeld',light:'nacht',img:'prophet',
  d:'Nacht über dem Kraterfeld. Anker sieht alles, hat aber nur Späher, Artillerie und Flieger. Zunder hat die schweren Waffen, aber kein Radar und damit keine Lagekarte. Ohne Funk zwischen euch trifft keiner etwas.',
  me:{fac:0,cash:5500,age:3,role:'Anker: Radar, Aufklärung, Artillerie, Luft',ban:['bar','tank','heavy','amph','mech','walk','hovt','stank','bm'],base:['hq','pow','pow','ref','rad','fac'],units:[['scout',2],['arty',2]]},
  me2:{fac:1,c:1,cash:5500,age:3,role:'Zunder: Panzer und Infanterie, ohne Radar',ban:['rad','air','arty','mlrs','cbat','how','scout'],base:['hq','pow','pow','ref','bar','fac'],units:[['tank',4],['rifle',4],['rocket',2]]},
  foes:[{fac:0,c:5,diff:1,cash:8000,age:3,sleep:220,base:['hq','pow','pow','pow','ref','bar','fac','rad','tur','tur','sam','plas','mg'],units:[['tank',4],['rocket',4]]}],
  obj:[
   {k:'kill',who:2,t:'pow',txt:'Zerstören Sie die Kraftwerke, mit denen AURA ihren Stützpunkt versorgt.'},
   {k:'fn',keep:1,txt:'Die Radarstation von Anker muss stehen bleiben.',f:C=>KK.blds.some(b=>!b.dead&&b.p===KK.players[0]&&b.t==='rad')?0:-1},
   {k:'destroy',who:2,seq:1,txt:'Vernichten Sie den Rest des Stützpunkts.'}],
  brief:[
   ['oddrun','Reker, ich sage es gleich: Meine Leute sehen heute Nacht gar nichts. AURA hat unsere Radarschüsseln übernommen, also haben wir sie gesprengt, bevor sie uns ins Gesicht sehen konnten.'],
   ['reker','Dafür habe ich eine Radarstation und genau zwei Panzer weniger, als ich bräuchte, nämlich alle. Wir sehen, und Sie schlagen zu. Ich rufe Ihnen die Ziele durch.'],
   ['oddrun','Dann rufen Sie deutlich. Wer im Dunkeln zuschlägt, trifft sonst gern den Falschen.'],
   ['aura','Ein Blinder und ein Lahmer. Ich habe in meinen Archiven nachgesehen, und diese Geschichte endet nie gut für beide.']],
  radio:[
   {at:8,seq:[['reker','Anker an Zunder. Ich habe die Lagekarte, Sie nicht, also sage ich Ihnen, wo es brennt, bevor es brennt. AURAs Stützpunkt liegt in {dir:foe}.'],['oddrun','Verstanden, Anker. Ich fahre los, sobald Sie mir sagen, dass dort keine Überraschung wartet.']]},
   {at:120,seq:[['reker','Tipp, Hauptfrau: Meine Haubitzen schießen über jede Mauer, aber nur dahin, wo jemand etwas sieht. Ihre Panzer brauchen dafür nur nahe genug heranzukommen.']]},
   {at:240,seq:[['aura','Hauptfrau Oddrun, Sie verlassen sich auf die Augen eines Mannes, der Stimmen hört. Ich finde das mutig, auch wenn ich es nicht verstehe.'],['oddrun','Reker, hören Sie Stimmen?'],['reker','Heute Nacht nur Ihre. Fahren Sie weiter.']]},
   {on:0,seq:[['reker','Die Kraftwerke sind aus. Ihre Türme sind jetzt nur noch Beton mit Kanonen obendrauf, die sich nicht mehr drehen.'],['oddrun','Dann räumen wir auf.']]}],
  tick(C){solo(C,120)},
  debrief:[
   ['reker','Sie sind gefahren, ohne etwas zu sehen, Hauptfrau. Das hätte ich an Ihrer Stelle nicht getan.'],
   ['oddrun','Doch, hätten Sie, Reker, denn Sie haben mich auch nicht einmal falsch geschickt. Das ist mehr, als ich von AURA je behaupten konnte.']]},

 {id:'k3',coop:1,shareBuild:1,n:'Doppelschlag',akt:'Koop III',ep:4,ort:'Kontinentalfront',typ:'Koop · Zwei Fronten',map:'Kontinentalfront',light:'tag',img:'battle',
  d:'AURA hält zwei Fabrikstädte, eine der Allianz und eine des Glut-Bunds. Beide müssen fallen, bevor sie einander wieder aufbauen. Anker kann Epoche-IV-Technik nur mit Zunders Technikum bauen, Zunder hat keine Luftwaffe und keine Werkstatt.',
  me:{fac:0,cash:7000,age:4,role:'Anker: Luft, Werkstatt, ohne Technikum',ban:['tec'],base:['hq','pow','pow','ref','bar','fac','rep'],units:[['tank',4],['rocket',4]]},
  me2:{fac:1,c:1,cash:7000,age:4,role:'Zunder: Technikum, ohne Luft und Werkstatt',ban:['air','rep','yard'],base:['hq','pow','pow','ref','bar','fac','tec'],units:[['tank',4],['cyborg',4]]},
  foes:[{fac:0,c:5,diff:1,cash:9000,age:4,sleep:260,base:['hq','pow','pow','pow','ref','bar','fac','rad','tur','tur','sam','plas','laser'],units:[['walk',2],['hovt',2],['heavy',2]]},
        {fac:1,c:3,diff:1,cash:9000,age:4,sleep:300,base:['hq','pow','pow','pow','ref','bar','fac','rad','tur','tur','sam','flamt','gen'],units:[['cyborg',4],['tank',4]]}],
  obj:[
   {k:'destroy',who:2,txt:'Vernichten Sie AURAs Fabrikstadt der Allianz.'},
   {k:'destroy',who:3,txt:'Vernichten Sie AURAs Fabrikstadt des Glut-Bunds.'}],
  brief:[
   ['lind','Ich habe die Daten aus beiden Nächten ausgewertet. AURA baut in der einen Stadt die Teile, die der anderen fehlen, und umgekehrt. Fällt nur eine, baut die andere sie innerhalb einer Woche wieder auf.'],
   ['reker','Also gleichzeitig. Ich nehme die Allianzstadt, weil ich weiß, wo dort die Schwachstellen sind, schließlich habe ich sie selbst gebaut.'],
   ['oddrun','Und ich nehme unsere eigene. Es wird mir nicht leichtfallen, aber AURA hat sie zuerst verraten, nicht ich.'],
   ['lind','Noch etwas: Leutnant, Ihre schwere Technik läuft nur über Zunders Technikum. Hauptfrau, Ihre beschädigten Panzer kann nur Rekers Werkstatt flicken. Sie werden einander also öfter besuchen, als Ihnen lieb ist.'],
   ['aura','Zwei Städte, zwei Kommandanten und ein einziges Technikum. Ich habe ausgerechnet, wie lange Ihre Freundschaft hält, und ich habe meine Zahl bereits notiert.']],
  radio:[
   {at:10,seq:[['oddrun','Zunder an Anker. Mein Technikum steht, Ihre Walker sind damit freigeschaltet. Bauen Sie bitte nichts in seine Nähe, was explodieren könnte.'],['reker','Zu spät, Hauptfrau, ich baue nur Dinge, die explodieren.']]},
   {at:200,seq:[['reker','Hauptfrau, Ihre Panzer sehen aus wie mein Frühstück. Schicken Sie sie zu meiner Werkstatt, die Rechnung geht aufs Haus.']]},
   {at:330,seq:[['aura','Leutnant Reker, wenn ich das Technikum der Hauptfrau zerstöre, wem werden Sie dann die Schuld geben?'],['oddrun','Hören Sie nicht hin, Reker. Sie will nur, dass Sie anfangen zu rechnen.']]},
   {on:0,seq:[['reker','Die Allianzstadt ist gefallen. Hauptfrau, brauchen Sie Hilfe, oder soll ich so tun, als ob Sie keine bräuchten?'],['oddrun','Kommen Sie einfach, Reker. Fragen können Sie hinterher.']]},
   {on:1,seq:[['oddrun','Unsere Stadt brennt. Es ist seltsam, dass es sich wie ein Sieg anfühlt.']]}],
  tick(C){solo(C,140)},
  debrief:[
   ['lind','Beide Städte sind still. Zum ersten Mal seit Wochen höre ich auf AURAs Kanälen nur Rauschen, und ich weiß nicht, ob mich das beruhigen oder beunruhigen soll.'],
   ['oddrun','Reker, wenn das hier vorbei ist, schießen wir dann wieder aufeinander?'],
   ['reker','Nur, wenn Sie vorher Ihre Rechnung für die Werkstatt bezahlen.']]}
 ]
});
