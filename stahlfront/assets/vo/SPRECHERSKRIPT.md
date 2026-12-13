# Sprecherskript „Die Kristallkriege“

Dieses Skript enthält alle gesprochenen Zeilen der Kampagne. Jede Zeile hat eine ID. Wenn zu einer ID eine Datei `assets/vo/<ID>.mp3` existiert und in der Liste `VOF` im Spiel eingetragen ist, spielt das Spiel die Aufnahme ab. Sonst liest der Browser den Text vor.

## Stimmen

- **Generalin Mara Voss** (`voss`): weiblich, Mitte 50, ruhig und trocken-sarkastisch, militärisch knapp, aber mit Wärme darunter. Spricht wie jemand, der schon zu viele Kriege erlebt hat und trotzdem Humor behalten hat.
- **Leutnant Jonas Reker** (`reker`): männlich, Ende 20, begeistert, schnell, leicht nerdig, macht Witze unter Druck. Klingt nach Funkgerät im Feld.
- **Prophet Ashur Vael** (`vael`): männlich, tief, langsam, sanft und dadurch bedrohlich. Predigerton, nie laut, jedes Wort sitzt.
- **AURA, Taktik-KI** (`aura`): weiblich und neutral, präzise, leicht ironisch, wie eine Bord-KI mit trockenem Humor. Gleichmäßiges Tempo.

## Hinweise für die Aufnahme (zum Beispiel in Gemini oder Google AI Studio)

- Format: MP3, Mono, 44,1 oder 48 kHz, Dateiname exakt wie die ID, also z. B. `m1_b1.mp3`.
- Jede Figur immer mit derselben Stimme und demselben Stil-Prompt erzeugen, damit sie über alle Missionen gleich klingt.
- Stil-Prompt-Beispiel für Gemini-TTS: „Lies den folgenden Text auf Deutsch als ruhige, trocken-humorvolle Generalin über Funk:“ und dann den Text.
- Die Funkverzerrung muss nicht mit aufgenommen werden; saubere Aufnahmen sind besser, ein Funkfilter lässt sich im Spiel ergänzen.


## Akt I · Funkstille

| ID | Sprecher | Text |
|---|---|---|
| `m1_t` | AURA, Taktik-KI | Akt eins, Funkstille. Epoche eins, Grenzland Valmor |
| `m1_b1` | Generalin Mara Voss | Kommandant, ich mache es kurz, denn die gute Nachricht passt in einen Satz und die schlechte nicht. Die gute lautet: Sie sind gelandet, und Sie haben einen Bauhof. |
| `m1_b2` | Generalin Mara Voss | Die schlechte lautet: Vor drei Wochen sind im Grenzland Valmor Kristalle vom Himmel gefallen. Seitdem hat sich keiner unserer Außenposten mehr gemeldet, und Funkstille ist nie ein gutes Zeichen. |
| `m1_b3` | Prophet Ashur Vael | Hört mich an, Kinder der Glut. Was vom Himmel fiel, ist kein Unglück, sondern ein Geschenk. Man hat es euch nur verschwiegen, weil man euch noch nie etwas geschenkt hat. |
| `m1_b4` | Generalin Mara Voss | Das war Ashur Vael. Er nennt sich Prophet, und erstaunlich viele Menschen glauben ihm. Seine Leute haben im Tal einen Außenposten errichtet. Bauen Sie Ihre Basis auf, und wenn Sie so weit sind, räumen Sie dieses Tal auf. |
| `m1_r1` | Leutnant Jonas Reker | Hier spricht Leutnant Reker. Wir sind gelandet, und es sind noch alle Schrauben dran. Ich schlage vor, Sie bauen zuerst ein Kraftwerk, Kommandant, denn ohne Strom ist eine Raffinerie nur ein sehr teurer Schuppen. |
| `m1_r2` | AURA, Taktik-KI | Hier spricht AURA, Ihre taktische Assistenz. Die Raffinerie arbeitet, und der Sammler ist bereits unterwegs. Ich habe ihm geraten, nicht mit den Kristallen zu sprechen. Er hat nicht geantwortet, was ich als gutes Zeichen werte. |
| `m1_r3` | Leutnant Jonas Reker | Die Kaserne steht, und die ersten Rekruten salutieren bereits, wenn auch noch in die falsche Richtung. Der Außenposten liegt jenseits der Hügel. Wir sollten eine anständige Truppe beisammen haben, bevor wir dort anklopfen. |
| `m1_r4` | Leutnant Jonas Reker | Kommandant, da kommen Leute über den Hügel, und sie sehen nicht aus, als wollten sie uns Kuchen vorbeibringen. Stellen Sie die Schützen vor die Raffinerie! |
| `m1_r5` | Leutnant Jonas Reker | Der Außenposten ist aufgewacht. Ab jetzt schicken sie uns regelmäßig Besuch, also sollten wir ihnen besser zuvorkommen. |
| `m1_d1` | Generalin Mara Voss | Saubere Arbeit, Kommandant. Allerdings haben wir in den Trümmern Funkcodes gefunden, die nicht vom Glut-Bund stammen. Irgendjemand hilft Vael, und ich hasse es, wenn man mir ein Rätsel schenkt, ohne die Lösung beizulegen. |

## Akt I · Nachtfalke

| ID | Sprecher | Text |
|---|---|---|
| `m2_t` | AURA, Taktik-KI | Akt eins, Nachtfalke. Epoche eins, Felsen von Karst |
| `m2_b1` | Generalin Mara Voss | Vael hat sich in den Felsen von Karst ein Lager gebaut. Es ist gut versteckt und noch besser bewacht. Die Geschütztürme hängen allerdings an drei Kraftwerken, und genau dort setzen wir an. |
| `m2_b2` | Generalin Mara Voss | Ich schicke Ihnen keine Armee, sondern Nachtfalke, unsere beste Elite-Einheit, mit einem kleinen Trupp. Sprengladungen werden per Rechtsklick an einem Gebäude angebracht. Wenn die Kraftwerke fallen, gehen in diesem Lager buchstäblich die Lichter aus. |
| `m2_b3` | Prophet Ashur Vael | Ihr kommt bei Nacht, wie es Diebe tun. Doch die Glut leuchtet auch im Dunkeln, und sie vergisst kein Gesicht. |
| `m2_r1` | Leutnant Jonas Reker | Nachtfalke ist abgesetzt. Ich sehe Hunde am Lagertor, und Hunde haben leider ausgezeichnete Nasen. Halten Sie Abstand und schalten Sie die Wachen einzeln aus. |
| `m2_r2` | AURA, Taktik-KI | Ein Kraftwerk ist zerstört. Gleichzeitig registriere ich einen Alarm im Lager. Die Wachen schwärmen aus, und ich fürchte, sie suchen nach Ihnen. |
| `m2_r3` | Leutnant Jonas Reker | Nur noch ein Kraftwerk! Die Geschütztürme laufen schon auf Notstrom, man hört sie bis hierher stottern. |
| `m2_d1` | Generalin Mara Voss | Das Lager ist blind und taub, und Ihr Trupp ist heil zurück. Vael selbst war allerdings nicht dort. Unsere Späher melden, dass seine Panzer auf Hügelwacht zurollen, und das gefällt mir überhaupt nicht. |

## Akt II · Die lange Nacht

| ID | Sprecher | Text |
|---|---|---|
| `m3_t` | AURA, Taktik-KI | Akt zwei, Die lange Nacht. Epoche zwei, Hügelwacht |
| `m3_b1` | Generalin Mara Voss | Unsere Fabriken laufen inzwischen rund um die Uhr, und wir bauen endlich Panzer. Bedauerlicherweise hatte der Glut-Bund dieselbe Idee, und er baut sie schneller. |
| `m3_b2` | Prophet Ashur Vael | Euer Hügel wird brennen, Kommandant. Und wenn sich der Rauch verzogen hat, wird niemand mehr wissen, wofür ihr ihn verteidigt habt. |
| `m3_b3` | Generalin Mara Voss | Hügelwacht ist der Schlüssel zum ganzen Tal. Unsere Panzerdivision braucht zehn Minuten, bis sie bei Ihnen ist. Halten Sie den Hügel so lange, und halten Sie vor allem den Bauhof. |
| `m3_r1` | Leutnant Jonas Reker | Die Späher melden große Verbände jenseits des Tals. Ich würde Ihnen jetzt gern etwas Beruhigendes sagen, aber mir fällt nichts ein. Bauen Sie Geschütztürme, Kommandant. |
| `m3_r2` | AURA, Taktik-KI | Die erste Angriffswelle ist unterwegs. Ich zähle Infanterie, Flammenwerfer und Panzer. Die Flammenwerfer würde ich zuerst bekämpfen, denn sie mögen Gebäude ganz besonders. |
| `m3_r3` | Leutnant Jonas Reker | Kommandant, sie kommen jetzt auch von der Flanke! Jemand dort drüben kann offenbar Karten lesen. |
| `m3_r4` | AURA, Taktik-KI | Ich registriere schwere Kettenfahrzeuge. Das ist vermutlich der letzte und größte Angriff. Falls Sie noch Credits haben, wäre jetzt ein ausgezeichneter Moment, sie auszugeben. |
| `m3_r5` | Generalin Mara Voss | Hier spricht Voss. Die Division ist eingetroffen, und sie hat schlechte Laune mitgebracht. Gut gehalten, Kommandant. |
| `m3_d1` | Generalin Mara Voss | Sie haben gehalten, und die Division kümmert sich jetzt um den Rest. Ihr nächster Auftrag ist leiser, aber nicht weniger wichtig. Wir brauchen die Kristallproben aus dem Flussland. |

## Akt II · Der Konvoi

| ID | Sprecher | Text |
|---|---|---|
| `m4_t` | AURA, Taktik-KI | Akt zwei, Der Konvoi. Epoche zwei, Brückenkopf am Varn |
| `m4_b1` | Generalin Mara Voss | In den Kristallproben vom Varn steckt vielleicht die Antwort darauf, warum die Kristalle wachsen. Drei Bergepanzer haben sie geladen, und Sie bringen sie sicher zur Evakuierungszone. |
| `m4_b2` | Leutnant Jonas Reker | Der Weg führt über die Brücken am Fluss. Wenn ich ein Hinterhalt wäre, würde ich genau dort warten. Ich bin zum Glück keiner, aber der Glut-Bund hat bestimmt jemanden, der das sehr gut kann. |
| `m4_b3` | Prophet Ashur Vael | Nehmt mit, so viel ihr tragen könnt. Die Glut wächst schneller, als sich eure Räder drehen. |
| `m4_r1` | Leutnant Jonas Reker | Der Konvoi steht bereit, und die Zone ist auf der Karte markiert. Schicken Sie die Panzer voraus und lassen Sie die Transporter nie allein. Bergepanzer sind tapfer, aber leider nicht kugelsicher. |
| `m4_r2` | AURA, Taktik-KI | Feindliche Einheiten nähern sich von der Flanke. Ich empfehle, den Konvoi kurz anzuhalten und die Eskorte nach außen zu drehen. |
| `m4_r3` | AURA, Taktik-KI | Achtung, ein Sprengwagen hält direkt auf den Konvoi zu! Er ist schneller, als mir lieb ist. Zerstören Sie ihn, bevor er nahe genug herankommt. |
| `m4_r4` | Leutnant Jonas Reker | Der erste Transporter ist in der Zone! Nur noch einer, Kommandant, dann haben wir es geschafft. |
| `m4_d1` | Generalin Mara Voss | Die Proben sind sicher, und das Labor hat die halbe Nacht durchgearbeitet. Das Ergebnis ist beunruhigend. Die Kristalle verändern den Boden, als würden sie ihn für etwas vorbereiten, das noch gar nicht hier ist. |

## Akt III · Das Technikum

| ID | Sprecher | Text |
|---|---|---|
| `m5_t` | AURA, Taktik-KI | Akt drei, Das Technikum. Epoche drei, Zitadelle Orsk |
| `m5_b1` | Generalin Mara Voss | Wir haben das Gehirn des Glut-Bundes gefunden. Es ist ein Technikum mitten in der Zitadelle Orsk, und darin liegen Vaels Pläne. |
| `m5_b2` | Generalin Mara Voss | Ich will dieses Gebäude unbeschädigt. Ihre Truppen schießen nicht von selbst darauf, und das ist Absicht. Sobald die Abwehr fällt, schicken Sie einen Pionier hinein. |
| `m5_b3` | Prophet Ashur Vael | Ihr wollt mein Wissen stehlen? Nehmt es nur. Wissen ist ein Feuer, und wer es in bloßen Händen trägt, verbrennt sich. |
| `m5_r1` | Leutnant Jonas Reker | Das Technikum ist markiert. Ich habe allen Kanonieren gesagt, dass sie es nicht einmal schief ansehen dürfen. |
| `m5_r2` | AURA, Taktik-KI | Ich habe eine verschlüsselte Übertragung abgefangen. Der Glut-Bund hat begonnen, die Datenbanken im Technikum zu löschen. Uns bleiben nur noch wenige Minuten. |
| `m5_r3` | Leutnant Jonas Reker | Noch eine Minute, dann sind die Daten weg! Wenn der Pionier jetzt nicht losläuft, können wir uns das Ganze sparen. |
| `m5_r4` | AURA, Taktik-KI | Das Technikum gehört uns, und die Löschung ist gestoppt. Ich übertrage die Daten. Es sind sehr viele Daten, und einige davon gefallen mir überhaupt nicht. |
| `m5_d1` | Generalin Mara Voss | Die Daten sind eindeutig, Kommandant. Vael will die Kristalle nicht einfach abbauen. Er will, dass sie die ganze Welt überwuchern, und er hat einen Weg gefunden, Ionenstürme zu entfesseln. |

## Akt III · Ionensturm

| ID | Sprecher | Text |
|---|---|---|
| `m6_t` | AURA, Taktik-KI | Akt drei, Ionensturm. Epoche drei, Krater von Sel |
| `m6_b1` | Generalin Mara Voss | Der Krater von Sel ist das Auge der Stürme. Dort wächst Vaels Macht, und dort werden wir sie zerschlagen. |
| `m6_b2` | Generalin Mara Voss | Unsere Forscher sind bereit für den nächsten großen Schritt. Mit Epoche vier bekommen wir Kampfläufer und Schwebepanzer. Ich habe die Prototypen gesehen, und ich gebe zu, dass ich kurz sprachlos war. |
| `m6_b3` | Prophet Ashur Vael | Spürt ihr den Sturm, Kommandant? Das ist der Atem einer neuen Welt. Ihr könnt ihn nicht aufhalten, ihr könnt höchstens die Luft anhalten. |
| `m6_r1` | Leutnant Jonas Reker | Die Instrumente spielen verrückt, und mein Kompass dreht sich im Kreis. Wenn der Sturm kommt, sind wir blind. Bauen Sie die Verteidigung auf, solange wir noch etwas sehen. |
| `m6_r2` | Leutnant Jonas Reker | Epoche vier! Die ersten Kampfläufer verlassen gerade das Werk, und der Boden wackelt bei jedem Schritt. Ich glaube, ich habe mich gerade ein kleines bisschen verliebt. |
| `m6_r3` | Prophet Ashur Vael | Euer Radar schweigt, Kommandant. Hört ihr jetzt endlich die Glut? |
| `m6_r4` | AURA, Taktik-KI | Seismische Erschütterungen direkt unter Ihrer Basis! Dort gräbt sich etwas nach oben, und ich bezweifle, dass es Maulwürfe sind. |
| `m6_d1` | Generalin Mara Voss | Der Krater gehört uns. Leider hat Vael rechtzeitig zwei Armeen im Kristallland zusammengezogen. Es wird Zeit für unsere Riesen. |

## Akt IV · Stählerne Riesen

| ID | Sprecher | Text |
|---|---|---|
| `m7_t` | AURA, Taktik-KI | Akt vier, Stählerne Riesen. Epoche vier, Kristallland |
| `m7_b1` | Generalin Mara Voss | Zwei Armeen und zwei Basen stehen zwischen uns und Vael. Er hat Cyborgs gebaut, halb Mensch und halb Maschine, und unsere Panzer können sie nicht einfach überrollen. |
| `m7_b2` | Prophet Ashur Vael | Fleisch vergeht, Kommandant. Meine Kinder vergehen nicht. Sie werden noch hier stehen, wenn eure Namen längst niemand mehr ausspricht. |
| `m7_b3` | Leutnant Jonas Reker | Unsere Kampfläufer sind einsatzbereit, und ich habe ihnen eigenhändig die Füße poliert. Es wird Zeit, dass die Erde ein bisschen bebt. |
| `m7_r1` | Leutnant Jonas Reker | Die Läufer stehen bereit und warten auf Ihren Befehl. Sie sind langsam, aber was ihnen in den Weg kommt, steht hinterher nicht mehr. |
| `m7_r2` | AURA, Taktik-KI | Seismische Aktivität: Tunnelpanzer bewegen sich unter der Oberfläche. Späher können sie aufspüren, und ich empfehle dringend, einen an der Basis zu parken. |
| `m7_r3` | Leutnant Jonas Reker | Sie brechen mitten in unserer Basis durch den Boden! Alle Mann zum Bauhof! |
| `m7_r4` | Generalin Mara Voss | Die erste Armee ist zerschlagen, sehr gut. Ich schicke Ihnen zwei weitere Läufer, frisch aus dem Werk und noch ganz ohne Kratzer. |
| `m7_r5` | Prophet Ashur Vael | Ihr zerbrecht meine Armeen, aber nicht meinen Glauben. Glaube braucht keine Panzerung. |
| `m7_d1` | Generalin Mara Voss | Vaels Armeen sind zerschlagen, und es bleibt nur noch die Glutsäule. Ruhen Sie sich eine Stunde aus, Kommandant. Danach beenden wir das. |

## Finale · Die Glutsäule

| ID | Sprecher | Text |
|---|---|---|
| `m8_t` | AURA, Taktik-KI | Finale, Die Glutsäule. Epoche vier, Festung Ascheturm |
| `m8_b1` | Generalin Mara Voss | Das ist sie, die Glutsäule. Sie verstärkt die Stürme, sie lässt die Kristalle wuchern, und sie ist eine Waffe, die alle paar Minuten zuschlägt. |
| `m8_b2` | Prophet Ashur Vael | Ihr seid weit gekommen, Kommandant, weiter als alle vor euch. Kommt nur näher. Die Glut hat lange auf euch gewartet. |
| `m8_b3` | Generalin Mara Voss | Alles, was wir haben, steht hinter Ihnen bereit. Behalten Sie die Ladeanzeige im Blick, denn wenn die Säule voll ist, schlägt sie zu. Viel Glück, Kommandant. Die ganze Welt sieht zu. |
| `m8_r1` | Leutnant Jonas Reker | Die Festung ist schwer befestigt: Plasmatürme, Raketen und mehr Cyborgs, als ich zählen möchte. Ich zähle sie trotzdem, das beruhigt mich irgendwie. |
| `m8_r2` | AURA, Taktik-KI | Die Glutsäule hat fast ihre volle Ladung erreicht. Ich empfehle, wichtige Gebäude zu verteilen und Einheiten nicht zu dicht zu parken. |
| `m8_r3` | Prophet Ashur Vael | Ihr verwundet meine Säule? Dann sollt ihr sehen, was sie beschützt! |
| `m8_r4` | Prophet Ashur Vael | Spürt ihr es? Die Säule singt. Bald hört die ganze Welt ihr Lied. |
| `m8_d1` | Generalin Mara Voss | Die Glutsäule ist gefallen, und die Stürme legen sich zum ersten Mal seit Monaten. Sie haben es geschafft, Kommandant. Ich bin nicht gut in Dankesreden, also nehmen Sie bitte einfach diesen Satz. |
| `m8_d2` | Leutnant Jonas Reker | Wir haben die Trümmer durchsucht, Generalin. Von Vael gibt es keine Spur, nur einen leeren Thron und sehr viel Asche. |
| `m8_d3` | Prophet Ashur Vael | Ihr habt eine Säule gestürzt, Kommandant. Eine einzige. Die Glut aber erlischt nie. |
| `m8_d4` | AURA, Taktik-KI | ENDE. Die Kristallkriege, Fortsetzung folgt? |

## Allgemein

| ID | Sprecher | Text |
|---|---|---|
| `g_storm_on` | AURA, Taktik-KI | Warnung: Ein Ionensturm zieht auf. Das Radar fällt aus, und es schlagen Blitze ein. Lassen Sie Fahrzeuge nicht in Gruppen auf offener Fläche stehen. |
| `g_storm_off` | AURA, Taktik-KI | Der Ionensturm ist abgeklungen, und das Radar ist wieder online. Ich habe die Schäden notiert, aber Sie wollen die Liste nicht sehen. |
