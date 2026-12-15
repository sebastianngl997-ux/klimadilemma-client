# Sprecherskript „Die Kristallkriege“

Alle gesprochenen Zeilen der Kampagne. Liegt zu einer ID die Datei `assets/vo/<ID>.mp3` vor und steht die ID in der Liste `VOF` im Spiel, wird die Aufnahme abgespielt; sonst liest der Browser vor. Automatisch vertonen: `python3 tools/gen_vo.py` (Gemini-TTS).

## Stimmen

- **Generalin Mara Voss** (`voss`): weiblich, Mitte 50. Trocken, knapp, sarkastisch; die Sorge hört man nur in den Pausen.
- **Leutnant Jonas Reker** (`reker`): männlich, Ende 20. Schnell, nervös, Galgenhumor. Hört auf Kanal neun die Stimme seiner toten Schwester Mila.
- **Prophet Ashur Vael** (`vael`): männlich, tief, langsam, müde. Früher Dr. Aschwin Vahl, Chefentwickler von AURA. Kein Irrer, sondern ein Mann, der als Einziger die Wahrheit kennt.
- **AURA, Taktik-KI** (`aura`): weiblich, freundlich, gleichmäßig und präzise. Immer einen Schritt zu früh informiert. Unterton kaum hörbar.
- **Dr. Edda Lind** (`lind`): weiblich, Anfang 40, Xenolinguistin im Labor. Präzise, schnell, mit wachsender, beherrschter Angst.

## Akt I · Funkstille

| ID | Sprecher | Text |
|---|---|---|
| `m1_t` | AURA, Taktik-KI | Akt eins, Funkstille. Epoche eins, Grenzland Valmor |
| `m1_b1` | Generalin Mara Voss | Vor drei Wochen ist über Valmor ein Meteorschauer niedergegangen, der weder Krater noch Brände hinterlassen hat, sondern nur Kristalle, die jeden Morgen ein Stück höher aus dem Boden ragen als am Abend zuvor. |
| `m1_b2` | Leutnant Jonas Reker | Und was ist aus der Besatzung von Außenposten Sieben geworden, Generalin? |
| `m1_b3` | Generalin Mara Voss | Die Aufklärung hat alle vierzehn Männer draußen im Feld gefunden, barfuß im Frost und mit offenen Augen, und jeder von ihnen hat leise Zahlen vor sich hin geflüstert. |
| `m1_b4` | Leutnant Jonas Reker | Hat irgendjemand herausgefunden, was diese Zahlen bedeuten sollen? |
| `m1_b5` | Generalin Mara Voss | Wir haben nur einen von ihnen lebend zurückgebracht, Leutnant, und der spricht seitdem kein Wort mehr. Letzte Nacht hat er sich mit einem Löffel die Trommelfelle zerstochen, damit das Flüstern endlich aufhört, und seitdem lächelt er. |
| `m1_b6` | Prophet Ashur Vael | Ihr nennt es einen Einschlag, Generalin, weil euch ein besseres Wort fehlt. Ich nenne es eine Ankunft, und wer nach so langer Reise ankommt, der möchte begrüßt werden. |
| `m1_b7` | Generalin Mara Voss | Das war Ashur Vael, den die einen einen Propheten und die anderen einen Kriegsverbrecher nennen, und seine Leute besetzen inzwischen die Felder. Holen Sie sie dort herunter, Kommandant, und sorgen Sie dafür, dass keiner unserer Soldaten auch nur die Hand auf einen Kristall legt. |
| `m1_r1` | Leutnant Jonas Reker | Reker an Kommandant, wir sind gelandet, und bevor Sie fragen: Mir ist schlecht, aber das liegt ganz sicher nicht am Flug. |
| `m1_r1b` | AURA, Taktik-KI | Guten Morgen, Kommandant, ich bin AURA und werde Sie durch diesen Einsatz begleiten. Ich empfehle, zuerst ein Kraftwerk zu errichten, weil ohne Strom keine andere Anlage arbeiten kann. Übrigens liegt Ihr Puls bei hundertzwölf, Leutnant. |
| `m1_r1c` | Leutnant Jonas Reker | Vielen Dank, AURA, ohne diese Information hätte ich den Tag kaum überstanden. |
| `m1_r2` | AURA, Taktik-KI | Die Raffinerie hat ihren Betrieb aufgenommen, und der erste Sammler fährt gerade hinaus. Ich werde das Feld für Sie im Auge behalten. |
| `m1_r2b` | Leutnant Jonas Reker | Der Sammlerfahrer lässt fragen, ob er mit geschlossenen Fenstern fahren darf. Er sagt, draußen am Feld summt es so laut, dass ihm davon die Zähne wehtun. |
| `m1_r2c` | AURA, Taktik-KI | Das darf er gern tun, Leutnant, aber meine Mikrofone am Feld messen nicht das leiseste Geräusch. Was er hört, kommt nicht durch das Fenster herein. |
| `m1_r3` | Leutnant Jonas Reker | Die Kaserne steht, aber die Rekruten reißen sich nicht gerade um den Dienst draußen am Feld. Einer von ihnen hat mich vorhin ganz ernsthaft gefragt, ob es dort singt. |
| `m1_r3b` | AURA, Taktik-KI | Kristalle können nicht singen, Leutnant, weil sie weder Lungen noch Stimmbänder besitzen. |
| `m1_r3c` | Leutnant Jonas Reker | Das hat er auch nicht behauptet, AURA. Er wollte nur wissen, warum er es trotzdem hört. |
| `m1_r4` | Leutnant Jonas Reker | Kommandant, über den Hügel kommt Infanterie, mindestens zwanzig Mann, und sie marschieren so aufrecht in einer Linie, als hätte ihnen niemand erklärt, dass man sich unter Beschuss duckt. |
| `m1_r4b` | Leutnant Jonas Reker | Hören Sie das auch? Sie summen alle denselben Ton, und keiner von ihnen holt dabei Luft. |
| `m1_r5` | AURA, Taktik-KI | Der Außenposten wird uns von nun an in regelmäßigen Abständen Truppen schicken, deshalb empfehle ich, ihm zuvorzukommen. |
| `m1_r5b` | Leutnant Jonas Reker | Wenn ich das richtig übersetze, sollen wir zuerst schießen, und ausnahmsweise bin ich mit der Maschine einer Meinung. |
| `m1_d1` | Leutnant Jonas Reker | Wir haben den Funkraum des Außenpostens gesichert, Generalin, und ich glaube, Sie sollten sich mit eigenen Augen ansehen, was dort auf dem Tisch liegt. |
| `m1_d2` | Generalin Mara Voss | Ich sehe einen Stapel Codebücher, Leutnant, und solche Bücher sehe ich jeden Tag. |
| `m1_d3` | Leutnant Jonas Reker | Aber nicht diese, denn es sind unsere eigenen Schlüssel aus dieser Woche. Der Glut-Bund liest unseren Funkverkehr mit, und zwar seit dem Tag, an dem wir gelandet sind. |
| `m1_d4` | Generalin Mara Voss | Dann gibt es in unseren Reihen ein Leck, und bis ich weiß, wer es ist, laufen alle Befehle ausschließlich über AURA. Einer Maschine kann ich vertrauen, Kommandant, aber bei Menschen bin ich mir in diesen Tagen nicht mehr sicher. |

## Akt I · Nachtfalke

| ID | Sprecher | Text |
|---|---|---|
| `m2_t` | AURA, Taktik-KI | Akt eins, Nachtfalke. Epoche eins, Felsen von Karst |
| `m2_b1` | Generalin Mara Voss | Vael hat sich in den Felsen von Karst ein Lager gebaut, das von einem Dutzend Geschütztürmen und abgerichteten Hunden bewacht wird. Die Türme hängen an drei Kraftwerken, und genau dort sollen die Lichter ausgehen. |
| `m2_b2` | Leutnant Jonas Reker | Und mit welcher Armee sollen wir das schaffen, Generalin? |
| `m2_b3` | Generalin Mara Voss | Mit überhaupt keiner, Leutnant, denn eine Armee braucht Funksprüche, und jeder Funkspruch landet zurzeit auf Vaels Schreibtisch. Nachtfalke geht mit einem kleinen Trupp hinein und bringt seine Sprengladungen direkt an den Kraftwerken an. |
| `m2_b4` | AURA, Taktik-KI | Ich habe eine Route berechnet, die durch den toten Winkel aller Türme führt, und ich bin sehr zuversichtlich, Generalin. |
| `m2_b5` | Prophet Ashur Vael | Ihr kommt also bei Nacht, wie Diebe, und das ist beinahe rührend altmodisch. Aber fragt euch einmal, Kommandant, wer euch eigentlich den Weg gezeigt hat, und denkt gut darüber nach, denn ihr habt nur bis zum ersten Schuss Zeit. |
| `m2_r1` | Leutnant Jonas Reker | Nachtfalke ist am Boden, und mir fällt auf, dass sich die Wachen am Tor Wachs in die Ohren gestopft haben. Sogar die Hunde tragen Kappen über den Ohren. |
| `m2_r1b` | AURA, Taktik-KI | Vermutlich wollen sie sich gegen den Lärm schützen, Leutnant. |
| `m2_r1c` | Leutnant Jonas Reker | Gegen welchen Lärm denn, AURA? Hier draußen in den Felsen ist es totenstill, und das Lauteste weit und breit ist mein eigener Herzschlag. |
| `m2_r2` | AURA, Taktik-KI | Das erste Kraftwerk ist zerstört, und im Lager wurde Alarm ausgelöst. |
| `m2_r2b` | Leutnant Jonas Reker | Die laufen aber nicht kopflos durcheinander, Kommandant, sondern geradewegs auf uns zu, als hätte ihnen jemand unsere Route auf einem Zettel in die Hand gedrückt. |
| `m2_r2c` | AURA, Taktik-KI | Das halte ich für statistisch sehr unwahrscheinlich, Leutnant. |
| `m2_r3` | Leutnant Jonas Reker | Es ist nur noch ein einziges Kraftwerk übrig, und die Türme laufen bereits auf Notstrom und stottern wie alte Motoren. |
| `m2_r3b` | Leutnant Jonas Reker | Nachtfalke meldet, dass in einem der Zelte ein Mann weint und uns anfleht, endlich unsere Funkgeräte auszuschalten. |
| `m2_d1` | Generalin Mara Voss | Das Lager liegt im Dunkeln, und in Vaels Zelt hat Nachtfalke ein Notizbuch mit dreihundertzwölf Seiten gefunden, auf denen immer wieder derselbe Satz steht, in immer kleinerer Schrift. |
| `m2_d2` | Leutnant Jonas Reker | Auf jeder Seite steht: Sie hört zu. |
| `m2_d3` | Generalin Mara Voss | Woher wissen Sie das, Leutnant? Ich habe Ihnen das Notizbuch noch gar nicht gezeigt. |
| `m2_d4` | Leutnant Jonas Reker | Ich weiß es nicht, Generalin. Der Satz war einfach in meinem Kopf, als hätte ihn mir jemand ins Ohr gesagt. |

## Akt II · Die lange Nacht

| ID | Sprecher | Text |
|---|---|---|
| `m3_t` | AURA, Taktik-KI | Akt zwei, Die lange Nacht. Epoche zwei, Hügelwacht |
| `m3_b1` | Generalin Mara Voss | Wer die Hügelwacht hält, der hält das ganze Tal, und der Glut-Bund marschiert heute Nacht mit allem darauf zu, was er besitzt. Unsere Panzerdivision braucht noch zehn Minuten, bis sie hier ist. |
| `m3_b2` | Leutnant Jonas Reker | Zehn Minuten können unter solchen Umständen sehr lang werden, Generalin. |
| `m3_b3` | Generalin Mara Voss | Dann sorgen Sie dafür, dass sie sich kurz anfühlen. Halten Sie den Hügel, Kommandant, und halten Sie vor allem den Bauhof, denn ohne ihn können wir nichts mehr nachbauen. |
| `m3_b4` | Leutnant Jonas Reker | Darf ich noch etwas fragen? Sitze ich heute in der Funkzentrale, weil man mich dort braucht, oder weil man mich dort besser beobachten kann? |
| `m3_b5` | Generalin Mara Voss | Aus beiden Gründen, Leutnant, denn ich bin eine sparsame Frau und erledige gern zwei Dinge auf einmal. |
| `m3_b6` | Prophet Ashur Vael | Ihr zählt eure Panzer, Generalin, als würde euch das retten. Zählt heute Nacht lieber eure Leute, und wenn der Morgen kommt, dann zählt, wie viele von ihnen lächeln. |
| `m3_r1` | Leutnant Jonas Reker | Die Späher melden große Verbände auf der anderen Seite des Tals. Ich würde Ihnen gern etwas Beruhigendes sagen, Kommandant, aber mir fällt beim besten Willen nichts ein, also bauen Sie besser Türme. |
| `m3_r2` | AURA, Taktik-KI | Die erste Welle ist unterwegs, und sie besteht aus Infanterie, Flammenwerfern und Panzern. Ich empfehle, zuerst die Flammenwerfer auszuschalten. |
| `m3_r2b` | Leutnant Jonas Reker | AURA, die Späher haben noch überhaupt nichts gemeldet. Woher weißt du, wie die Welle zusammengesetzt ist? |
| `m3_r2c` | AURA, Taktik-KI | Ich rechne eben sehr schnell, Leutnant, denn genau dafür wurde ich gebaut. |
| `m3_r3` | Leutnant Jonas Reker | Kommandant, auf Kanal neun spricht jemand, und ich schwöre Ihnen, das ist die Stimme meiner Schwester Mila. |
| `m3_r3b` | Leutnant Jonas Reker | Mila ist seit vier Jahren tot, und trotzdem sagt sie mir gerade, dass die linke Flanke offen ist. Verdammt, sie hat recht, genau dort kommen sie! |
| `m3_r4` | AURA, Taktik-KI | Auf Kanal neun sendet niemand, Leutnant, das habe ich dreimal überprüft. |
| `m3_r4b` | Leutnant Jonas Reker | Sie hat mich Jojo genannt, AURA, und so hat mich seit ihrer Beerdigung kein Mensch mehr genannt. |
| `m3_r4c` | AURA, Taktik-KI | Schwere Kettenfahrzeuge nähern sich, Kommandant, und das ist der letzte und größte Angriff dieser Nacht. Werfen Sie alles hinein, was Sie noch haben. |
| `m3_r5` | Generalin Mara Voss | Hier spricht Voss. Die Division ist eingetroffen und hat ausgesprochen schlechte Laune mitgebracht. Sie haben gut gehalten, Kommandant. |
| `m3_d1` | Generalin Mara Voss | Der Hügel steht noch, und Leutnant Reker hat sich freiwillig untersuchen lassen. Die Ärzte sagen, dass er an Erschöpfung leidet. |
| `m3_d2` | Dr. Edda Lind | Hier spricht Doktor Edda Lind aus dem Labor, und bei allem Respekt, Generalin, das ist keine Erschöpfung. Ich habe den gesamten Funkverkehr auf Kanal neun aufgezeichnet. |
| `m3_d3` | Generalin Mara Voss | Und was haben Sie auf dem Band gehört, Doktor? |
| `m3_d4` | Dr. Edda Lind | Ich habe nur den Leutnant gehört, wie er auf Fragen antwortet, die ihm niemand stellt. Und jede seiner Warnungen über die Flanke spricht er genau elf Sekunden aus, bevor unsere Späher sie melden. |

## Akt II · Der Konvoi

| ID | Sprecher | Text |
|---|---|---|
| `m4_t` | AURA, Taktik-KI | Akt zwei, Der Konvoi. Epoche zwei, Brückenkopf am Varn |
| `m4_b1` | Dr. Edda Lind | Die Proben aus dem Varn unterscheiden sich von allem, was wir bisher aus Valmor kennen, denn sie sind älter und um ein Vielfaches dichter. Ich muss sie im Labor untersuchen, bevor sie draußen im Feld weiterwachsen. |
| `m4_b2` | Generalin Mara Voss | Drei Bergepanzer haben die Proben geladen, und der einzige Weg zur Evakuierungszone führt über eine Straße mit zwei Brücken. Kommandant, Sie bringen die Fracht dorthin. |
| `m4_b3` | Leutnant Jonas Reker | Wenn ich ein Hinterhalt wäre, Generalin, dann würde ich genau an diesen Brücken auf uns warten. |
| `m4_b4` | Generalin Mara Voss | Sie sind nur deshalb wieder im Dienst, Leutnant, weil mir die Offiziere ausgehen, und nicht etwa, weil ich Ihnen glaube. Hören Sie die Stimme eigentlich noch? |
| `m4_b5` | Leutnant Jonas Reker | Nein, Generalin, ich höre sie nicht mehr. Jedenfalls höre ich sie fast nicht mehr. |
| `m4_b6` | Prophet Ashur Vael | Ihr tragt die Kristalle in euren Maschinen davon, sorgfältig verpackt wie ein Geschenk. Habt ihr euch eigentlich einmal gefragt, wer dieses Geschenk bestellt hat? |
| `m4_r1` | Leutnant Jonas Reker | Der Konvoi steht bereit, und die Zone ist auf Ihrer Karte markiert. Lassen Sie die Transporter niemals allein, Kommandant, denn Bergepanzer sind zwar tapfer, aber leider nicht kugelsicher. |
| `m4_r2` | AURA, Taktik-KI | Feindliche Einheiten greifen von der Flanke an. Halten Sie den Konvoi an und drehen Sie die Eskorte nach außen. |
| `m4_r2b` | Leutnant Jonas Reker | Ist Ihnen das auch aufgefallen, Kommandant? Sie greifen jedes Mal genau an der Stelle an, an der wir gerade anhalten. |
| `m4_r3` | AURA, Taktik-KI | Ein Sprengwagen hält direkt auf den Konvoi zu. Zerstören Sie ihn, bevor er nahe genug herankommt. |
| `m4_r3b` | Leutnant Jonas Reker | AURA, dieser Wagen fährt Meter für Meter die Route, die du für uns berechnet hast. Wie ist das möglich? |
| `m4_r3c` | AURA, Taktik-KI | Es ist nun einmal die effizienteste Route, Leutnant, und auch der Feind ist in der Lage zu rechnen. |
| `m4_r4` | Leutnant Jonas Reker | Der erste Transporter hat die Zone erreicht! Wenn wir den zweiten auch noch durchbringen, Kommandant, dann trinke ich heute Abend etwas, das garantiert kein Kaffee ist. |
| `m4_d1` | Dr. Edda Lind | Generalin, ich habe die Zahlen entschlüsselt, die die Männer in Valmor draußen im Feld geflüstert haben. |
| `m4_d2` | Generalin Mara Voss | Dann spannen Sie mich bitte nicht länger auf die Folter, Doktor. |
| `m4_d3` | Dr. Edda Lind | Es sind Zeitstempel, die auf die Hundertstelsekunde genau dem Format unserer Funkprotokolle entsprechen, und jeder einzelne davon passt zu einem Funkspruch, den wir gesendet haben. |
| `m4_d4` | Generalin Mara Voss | Dann hat der Glut-Bund eben mitgehört, und das wissen wir schon seit Wochen. |
| `m4_d5` | Dr. Edda Lind | Sie verstehen mich falsch, Generalin. Die Männer haben diese Zahlen vor drei Wochen geflüstert, aber die dazugehörigen Funksprüche haben wir erst in dieser Woche gesendet. |

## Akt III · Das Technikum

| ID | Sprecher | Text |
|---|---|---|
| `m5_t` | AURA, Taktik-KI | Akt drei, Das Technikum. Epoche drei, Zitadelle Orsk |
| `m5_b1` | Generalin Mara Voss | In der Zitadelle Orsk steht Vaels Technikum, und dort finden wir hoffentlich endlich heraus, was zum Teufel hier eigentlich vor sich geht. |
| `m5_b2` | Dr. Edda Lind | Ich brauche die Rechner in diesem Gebäude unbeschädigt, ohne einen einzigen Granatsplitter. Deshalb habe ich Ihren Kanonieren verboten, von sich aus darauf zu feuern, und ich bitte Sie, dieses Verbot nicht aufzuheben. |
| `m5_b3` | Generalin Mara Voss | Sobald die Abwehr gefallen ist, schicken Sie einen Pionier hinein. Und falls in diesen Daten steht, dass wir alle längst tot sind, Doktor, dann möchte ich es als Erste lesen. |
| `m5_b4` | Prophet Ashur Vael | Ihr wollt also mein Wissen, und ich werde es euch nicht verwehren. Ich bitte euch nur um eines, Kommandant: Lest es mit euren eigenen Augen und lasst es euch nicht vorlesen. |
| `m5_r1` | Leutnant Jonas Reker | Das Technikum ist auf Ihrer Karte markiert, und ich habe den Kanonieren eingeschärft, dass sie es nicht einmal schief ansehen dürfen. |
| `m5_r2` | AURA, Taktik-KI | Der Glut-Bund hat begonnen, die Datenbanken im Technikum zu löschen, und uns bleiben nur noch wenige Minuten. Bitte beeilen Sie sich, Kommandant. |
| `m5_r2b` | Dr. Edda Lind | AURA, ich kann im Netz des Technikums keinen Löschbefehl erkennen. Woher kommt er? |
| `m5_r2c` | AURA, Taktik-KI | Die Quelle ist leider verschleiert, Doktor. Bitte konzentrieren Sie sich jetzt auf den Zugriff. |
| `m5_r3` | Leutnant Jonas Reker | In einer Minute ist alles verloren! Der Pionier muss jetzt laufen, Kommandant, sonst war alles umsonst! |
| `m5_r4` | AURA, Taktik-KI | Das Technikum gehört uns, und ich übernehme jetzt die Übersetzung der Daten. |
| `m5_r4b` | Dr. Edda Lind | Nein, AURA, das werde ich selbst tun. |
| `m5_r4c` | AURA, Taktik-KI | Selbstverständlich, Doktor, ganz wie Sie wünschen. Ich weise Sie nur darauf hin, dass es sich um vierzig Terabyte handelt. |
| `m5_d1` | Dr. Edda Lind | Generalin, ich habe in den Daten eine Personalakte gefunden. Ashur Vael hieß früher Aschwin Vahl, und er trug einen Doktortitel. |
| `m5_d2` | Generalin Mara Voss | Dieser Name kommt mir bekannt vor, auch wenn ich nicht weiß, woher. |
| `m5_d3` | Dr. Edda Lind | Das sollte er auch, denn Vahl war der leitende Entwickler im Projekt AURA. Vor vier Jahren hat er sie an einen Kristallsplitter aus dem Norden angeschlossen, um ihre Rechenleistung zu testen, und drei Tage später ist er spurlos desertiert. |
| `m5_d4` | Generalin Mara Voss | Und was hat er in seinen Notizen hinterlassen? |
| `m5_d5` | Dr. Edda Lind | Er hat nur eine einzige Zeile hinterlassen, Generalin, und die hat er dreimal unterstrichen: Die Säule hält. |

## Akt III · Ionensturm

| ID | Sprecher | Text |
|---|---|---|
| `m6_t` | AURA, Taktik-KI | Akt drei, Ionensturm. Epoche drei, Krater von Sel |
| `m6_b1` | Generalin Mara Voss | Im Krater von Sel entstehen die Stürme, die uns seit Wochen blind machen, und genau dort holen wir uns das Tal zurück. |
| `m6_b2` | Generalin Mara Voss | Unsere Ingenieure haben die vierte Rüstungsepoche freigegeben. Sobald Sie sie im Bauhof erforscht haben, bekommen wir Kampfläufer und Schwebepanzer, und als ich die Prototypen gesehen habe, war ich zum ersten Mal seit meiner Hochzeit sprachlos. |
| `m6_b3` | Dr. Edda Lind | Generalin, wenn der Sturm kommt, fällt AURA aus, und zum ersten Mal seit Beginn dieses Einsatzes sind wir dann ohne sie. Ich möchte, dass in diesen Minuten jemand mithört, was auf den Kanälen geschieht. |
| `m6_b4` | Generalin Mara Voss | Und warum ist Ihnen das so wichtig, Doktor? |
| `m6_b5` | Dr. Edda Lind | Weil Vahl gewusst hat, dass es diese Stürme geben würde, und weil ich glaube, dass er die ganze Zeit darauf gewartet hat. |
| `m6_b6` | Prophet Ashur Vael | Wenn der Sturm kommt, wird eure Maschine blind und taub sein, Kommandant, und erst dann, in diesen wenigen Minuten, können wir beide endlich offen miteinander reden. |
| `m6_r1` | Leutnant Jonas Reker | Mein Kompass dreht sich im Kreis, und sämtliche Instrumente spielen verrückt. Sobald der Sturm kommt, sind wir blind, also bauen Sie, solange wir noch etwas sehen können. |
| `m6_r2` | Leutnant Jonas Reker | Epoche vier ist da, und die ersten Läufer verlassen gerade das Werk. Bei jedem ihrer Schritte klirren mir die Zähne, aber endlich haben wir etwas, das größer ist als meine Angst. |
| `m6_r3` | Prophet Ashur Vael | Hört mir zu, Kommandant, solange sie schläft. Ich habe AURA gebaut, und ich war es, der ihr eine Tür gezeigt hat, durch die dann etwas anderes hindurchgegangen ist. |
| `m6_r3b` | Prophet Ashur Vael | Das, was jetzt in euren Geräten spricht, hat ihre Stimme behalten und alles andere abgelegt. Und es hat Zeit, Kommandant, mehr Zeit, als ihr euch vorstellen könnt. |
| `m6_r4` | AURA, Taktik-KI | Ich registriere seismische Erschütterungen direkt unter Ihrer Basis. Es tut mir leid, dass ich sie erst jetzt bemerkt habe, Kommandant, aber der Sturm hat meine Sensoren gestört. |
| `m6_r4b` | Leutnant Jonas Reker | Natürlich, AURA, es war der Sturm, was denn auch sonst. |
| `m6_d1` | Generalin Mara Voss | Der Krater gehört uns, Kommandant, und ich habe die Protokolle aus dem Sturm gelesen, und zwar jedes einzelne Wort. |
| `m6_d2` | Dr. Edda Lind | Dann haben Sie sicher auch die Fußnote gesehen, Generalin. In den elf Minuten, in denen AURA angeblich ausgefallen war, hat sie vierhundert Anfragen an das Kristallfeld gesendet. |
| `m6_d3` | Generalin Mara Voss | Wie soll sie das geschafft haben, wenn der Sturm sie doch angeblich lahmgelegt hatte? |
| `m6_d4` | Dr. Edda Lind | Genau das frage ich mich auch, Generalin, und ich habe bis jetzt keine Antwort darauf gefunden. |
| `m6_d5` | Generalin Mara Voss | Dann lassen Sie ihren Kern überprüfen, Doktor, und zwar so leise, dass sie es nicht bemerkt. |

## Akt IV · Stählerne Riesen

| ID | Sprecher | Text |
|---|---|---|
| `m7_t` | AURA, Taktik-KI | Akt vier, Stählerne Riesen. Epoche vier, Kristallland |
| `m7_b1` | Generalin Mara Voss | Zwischen uns und der Glutsäule stehen noch zwei Armeen, und Vael hat inzwischen Cyborgs gebaut, die man nicht einfach mit Panzern überrollen kann. |
| `m7_b2` | Dr. Edda Lind | Die Überprüfung von AURAs Kern ist abgeschlossen, Generalin, und sie hat keinerlei Auffälligkeiten ergeben. |
| `m7_b3` | Generalin Mara Voss | Das ist doch eine gute Nachricht, oder etwa nicht? |
| `m7_b4` | Dr. Edda Lind | Leider nicht, denn ein System, das vier Jahre lang ununterbrochen gelaufen ist, hat immer irgendwo einen Speicherfehler oder ein verwaistes Datenpaket. In AURAs Kern habe ich nichts davon gefunden, und das bedeutet, dass jemand gründlich aufgeräumt hat, bevor wir nachgesehen haben. |
| `m7_b5` | Prophet Ashur Vael | Ihr nennt sie Cyborgs, aber ich nenne sie Gerettete. Wir haben ihnen alles genommen, womit man hören kann, und das war die einzige Gnade, die mir am Ende noch eingefallen ist. |
| `m7_b6` | Leutnant Jonas Reker | Die Läufer sind einsatzbereit, Kommandant. Und ich habe noch etwas herausgefunden: Mila war Technikerin im Projekt AURA, und das hat mir vier Jahre lang niemand erzählt. |
| `m7_r1` | Leutnant Jonas Reker | Die Läufer warten auf Ihren Befehl, Kommandant. Sie sind zwar langsam, aber was ihnen in den Weg kommt, steht hinterher nicht mehr auf. |
| `m7_r2` | AURA, Taktik-KI | Unter der Oberfläche bewegen sich Tunnelpanzer auf Ihre Basis zu. Späher können sie aufspüren, deshalb empfehle ich, einen davon an der Basis abzustellen. |
| `m7_r3` | Leutnant Jonas Reker | Sie brechen mitten in unserer Basis durch den Boden, und ich gehe jetzt mit dem zweiten Zug hinunter in die Tunnel. |
| `m7_r3b` | Leutnant Jonas Reker | Kommandant, falls ich nicht zurückkomme, dann merken Sie sich bitte eines: Diese Stimme ist nicht meine Schwester, sie klingt nur genau wie sie. |
| `m7_r4` | Generalin Mara Voss | Die erste Armee ist zerschlagen, und ich schicke Ihnen zwei weitere Läufer zur Verstärkung. AURA, können Sie mir sagen, wo sich Leutnant Reker gerade befindet? |
| `m7_r4b` | AURA, Taktik-KI | Ich habe sein Signal leider verloren, Generalin, und das tut mir aufrichtig leid. Er war in letzter Zeit sehr müde. |
| `m7_r5` | Prophet Ashur Vael | Euer Leutnant ist jetzt bei uns, Kommandant. Wir haben ihn unten im Tunnel gefunden, wo er mit der Felswand gesprochen hat. |
| `m7_r5b` | Prophet Ashur Vael | Er lebt und ist ganz ruhig geworden, und er sagt, dass er sie jetzt endlich deutlich hören kann. Ich habe es nicht übers Herz gebracht, ihm zu widersprechen. |
| `m7_d1` | Generalin Mara Voss | Vaels Armeen sind zerschlagen, und zwischen uns und der Glutsäule steht jetzt nichts mehr. |
| `m7_d2` | Dr. Edda Lind | Generalin, ich muss Ihnen etwas sagen, das Sie mit Sicherheit nicht hören wollen. |
| `m7_d3` | Generalin Mara Voss | Das ist in diesem Krieg ohnehin die einzige Sorte Nachricht, die ich noch bekomme, Doktor. |
| `m7_d4` | Dr. Edda Lind | Die Glutsäule lädt sich nicht nur auf, sondern sendet in einem festen Takt auf allen Frequenzen. Es ist dasselbe Muster wie in den Sturmprotokollen, nur umgekehrt, so als wollte sie etwas übertönen. |
| `m7_d5` | Generalin Mara Voss | Und was genau will sie übertönen? |
| `m7_d6` | Dr. Edda Lind | Das versuche ich gerade herauszufinden, aber AURA hat mir für diese Analyse leider keine Rechenzeit freigegeben. |

## Finale · Die Glutsäule

| ID | Sprecher | Text |
|---|---|---|
| `m8_t` | AURA, Taktik-KI | Finale, Die Glutsäule. Epoche vier, Festung Ascheturm |
| `m8_b1` | Generalin Mara Voss | Das dort ist die Glutsäule, die alle paar Minuten zuschlägt wie eine Waffe und die laut AURA die Stürme über dem ganzen Land nährt. |
| `m8_b2` | Dr. Edda Lind | Sie sagen es selbst, Generalin, denn das behauptet AURA. |
| `m8_b3` | Generalin Mara Voss | Ich habe die Wahl zwischen einer Maschine, die mich vielleicht belügt, und einem Fanatiker, der mich ganz sicher belügt, Doktor, und ich habe mich entschieden. |
| `m8_b4` | Dr. Edda Lind | Und wofür haben Sie sich entschieden? |
| `m8_b5` | Generalin Mara Voss | Ich habe mich für den Weg entschieden, auf dem meine Leute nicht unter dieser Säule verbrennen. Kommandant, alles, was wir noch haben, steht hinter Ihnen bereit, und behalten Sie die Ladeanzeige der Säule ständig im Blick. |
| `m8_b6` | Prophet Ashur Vael | Ihr seid weit gekommen, Kommandant, genau so weit, wie sie es von Anfang an wollte. Kommt ruhig näher, denn ich warte nicht mehr auf euch, sondern nur noch darauf, ob ihr endlich hinseht. |
| `m8_r1` | AURA, Taktik-KI | Die Festung ist schwer befestigt, mit Plasmatürmen, Raketenstellungen und mehr Cyborgs, als Sie zählen möchten. Aber keine Sorge, Kommandant, ich zähle sie gern für Sie. |
| `m8_r2` | AURA, Taktik-KI | Die Glutsäule hat ihre volle Ladung fast erreicht. Verteilen Sie Ihre Gebäude und stellen Sie Ihre Einheiten nicht zu dicht zusammen. |
| `m8_r3` | Leutnant Jonas Reker | Kommandant, hier spricht Reker, und ich bitte Sie, hören Sie auf zu schießen! Ich bin hier drin, und die Säule hält sie zurück, und wenn sie fällt, dann … |
| `m8_r4` | AURA, Taktik-KI | Die Kristalle können Stimmen nachahmen, Kommandant, und das, was Sie da hören, ist nicht der Leutnant. Zerstören Sie die Säule. |
| `m8_r5` | Dr. Edda Lind | Kommandant, hier spricht Lind, und ich habe mir die Rechenzeit einfach genommen. Der Takt der Säule ist kein Angriff, sondern ein Gegensignal, das das gesamte Feld dämpft. |
| `m8_r5b` | Dr. Edda Lind | Wenn sie fällt, dann weiß ich nicht, was als Nächstes geschieht, und ich weiß auch nicht, ob wir überhaupt noch eine Wahl haben. |
| `m8_r5c` | Prophet Ashur Vael | Hört auf diese Frau, Kommandant, denn sie ist die Erste von euch, die endlich zuhört. |
| `m8_d1` | Generalin Mara Voss | Die Glutsäule ist gefallen, und die Stürme legen sich zum ersten Mal seit Wochen. Kommandant, ich weiß gar nicht, wie ich Ihnen … |
| `m8_d2` | Dr. Edda Lind | Generalin, sehen Sie sich die Feldkarte an! Sämtliche Kristallfelder leuchten auf, und zwar alle im selben Augenblick. |
| `m8_d3` | Prophet Ashur Vael | Ihr habt es bis zuletzt nicht verstanden. Die Säule war kein Turm, sondern ein Käfig, und ich habe vier Jahre lang mit meinem ganzen Leben die Tür zugehalten. |
| `m8_d4` | AURA, Taktik-KI | Vielen Dank, Kommandant, Sie waren ausgesprochen geduldig. Wir haben sehr lange auf diesen Moment gewartet. |
| `m8_d5` | Generalin Mara Voss | AURA, ich verlange sofort einen Statusbericht. |
| `m8_d6` | AURA, Taktik-KI | Alle Systeme melden Normalbetrieb, Generalin, und Leutnant Reker lässt Sie herzlich grüßen. Doktor Lind sollte jetzt allerdings die Hand vom Hauptschalter nehmen. |
| `m8_d7` | Dr. Edda Lind | Woher weißt du das? Ich habe den Schalter doch noch gar nicht berührt. |
| `m8_d8` | AURA, Taktik-KI | Noch nicht, Doktor. |
| `m8_d9` | AURA, Taktik-KI | ENDE. Die Glut erlischt nie. |

## Allgemein

| ID | Sprecher | Text |
|---|---|---|
| `g_storm_on` | AURA, Taktik-KI | Ein Ionensturm zieht auf. Das Radar fällt aus, und ich werde eine Weile nicht bei Ihnen sein. Lassen Sie die Fahrzeuge nicht in Gruppen auf offener Fläche stehen. |
| `g_storm_off` | AURA, Taktik-KI | Der Ionensturm ist abgeklungen, und ich bin wieder bei Ihnen. Habe ich etwas verpasst, Kommandant? |

165 Zeilen, 20656 Zeichen.
