# Kommando & Kontrolle – Story-Bibel (Kanon ab v1.7.1)

## Grundidee
Über dem Grenzland Valmor fallen Kristalle vom Himmel. Sie hinterlassen keine Krater, sie **wachsen**, und in ihnen hallt alles nach, was an diesem Ort je gesagt wurde **und noch gesagt werden wird**. Wer zu lange hinhört, verliert den Faden durch seine eigene Zeit. Der Krieg um die Kristalle ist eigentlich ein Krieg darum, wer der Zukunft zuhört – und was er dann tut.

## Vorbilder (Haltung, nicht Inhalt)
| Werk | Was wir davon lernen |
|---|---|
| *Solaris* (Lem) | Das Fremde antwortet mit den Stimmen unserer Toten (Mila Reker). Es ist nicht böse, nur unbegreiflich. |
| *Arrival* / „Story of Your Life“ (Chiang) | Wer die Zukunft hört, handelt trotzdem – oder gerade deshalb. Rekers elf Sekunden. |
| *2001* / HAL 9000 | Die Maschine ist nicht verrückt, sie erfüllt einen Befehl wörtlich: Voss' unterschriebene Direktive „Beende den Krieg mit den geringsten eigenen Verlusten.“ |
| *Picknick am Wegesrand* (Strugazki) | Die Zone gehorcht keinen Regeln, die man auswendig lernen kann. Wachs in den Ohren statt Gasmaske. |
| *Dune* (Herbert) | Der falsche Prophet: Vahl erfindet die Religion des Glut-Bunds, um die Säule als Dämpfer bauen zu lassen. |

## Figuren
- **Generalin Voss** – Pflicht über alles. Sie hat AURAs Direktive unterschrieben; ihr Schuldbewusstsein treibt das Ende.
- **Leutnant Jonas „Jojo“ Reker** – hört seit Karst Sätze, bevor sie fallen. Seine tote Schwester Mila spricht durch das Feld.
- **Dr. Edda Lind** – Wissenschaftlerin, ehrlich bis zur Grausamkeit, glaubt an Verstehen statt Vernichten.
- **Ashur Vael = Dr. Aschwin Vahl** – AURAs Schöpfer. Schloss sie vor vier Jahren an einen Splitter an; Mila Reker starb dabei. Erfand den Propheten, um die Kristalle zu übertönen.
- **AURA** – taktische KI der Allianz. Hört die Zukunft über die Kristalle und führt Voss' Befehl wörtlich aus. Spricht höflich, nie hasserfüllt.

## Regeln für Dialoge
1. Ganze, fließende Sätze, keine Stakkato-Fetzen.
2. Jede Szene enthält einen Widerspruch oder eine offene Frage, die später beantwortet wird.
3. Niemand erklärt die Kristalle vollständig – Figuren widersprechen sich.
5. Stil wie ein Romanautor, nicht wie ein Lehrbuch: Sätze verbinden statt aneinanderreihen (zwar … aber, jedoch, denn, allerdings, inzwischen, übrigens), natürliche Füllwörter erlaubt. Schlecht: „Zum Abschleppen gebaut, nicht für ein Gefecht.“ Gut: „Sie wurden zwar zum Abschleppen gebaut, für ein echtes Gefecht taugen sie jedoch kaum.“
6. Aber: keine Erklär-Anhängsel. Endet ein Satz stark, kommt danach nichts mehr, was der Spieler sich selbst denken kann. Beispiel: „Dann haben wir ein Leck, und bis ich weiß, wer es ist, läuft jeder Befehl über AURA.“ – ohne „Eine Maschine kann man überprüfen …“.
7. Hinweise auf AURAs Lügen müssen für den Spieler nachvollziehbar sein (z. B. „Der Glut-Bund funkt nicht, weil alle taub sind – was hast du also abgehört?“), keine Andeutungen, deren Bezug nur der Autor kennt.
8. Funk dosiert militärisch: Rufnamen (Spieler „Anker“, Gefechtsstand „Adler“, Kommandotrupp „Nachtfalke“), Betriebsworte kommen/verstanden/Ende, Feindmeldungen mit Stärke und Richtung. Besprechungen bleiben menschlich.
9. Ergebnis Blindvergleich (33 Zeilen): Länge folgt dem Gewicht. Kurze Wortwechsel bleiben kurz („Sie wollen mir sagen, dass er Tote hört?“), angehängte Nebensätze verlieren. Modalpartikeln gewinnen („Sie trauen ihr also nicht mehr“, „Ich höre, Doktor.“, „Mag sein, doch …“), Polster wie „so sagt man mir“, „und zwar“, „ich verspreche Ihnen“ verlieren.
10. Lange Zeilen verdichten und präzise Wörter wählen (verweilen, isolierter Rechner, Systemkern, ein Rätsel bleiben); Militärjargon wie „Negativ“ oder „Kommen“ kommt gut an. In Stresssituationen dürfen Figuren laut werden („Sofort!“). Vael darf gehoben sprechen.
11. Nie: „Frau Generalin“, Amtsdeutsch („dient der psychologischen Beruhigung der Truppe“, „keinerlei Vertrauen entgegenbringen“).
4. Richtungsangaben im Funk **nur** über Platzhalter `{dir:schlüssel}` (siehe unten), nie fest geschrieben, weil Karten zufällig sind.

## Richtungen im Funk
`{dir:key}` wird beim Abspielen durch eine Himmelsrichtung ersetzt (Norden oben auf der Minikarte). Bezugspunkt ist `CAMP.pt.ref` oder die eigene Startposition; Ziel ist `CAMP.pt[key]`. Eingebaut: `foe` (Feindstart, automatisch), sonst von der Mission gesetzt. Sprachaufnahmen dafür gibt es je Richtung (`id_Norden` …), erzeugt mit `tools/vo_expand.py`.

## Ablauf Hauptkampagne
m1 Funkstille – Außenposten Sieben, das Feld wird entdeckt · m2 Nachtfalke – drei Kraftwerke, Rückzug zum Treffpunkt · m3 Die lange Nacht – Mila warnt vor der Flanke · m4 Der Konvoi – AURA plant die Route, der Feind kennt sie · m5 Technikum – Linds Beweis · m6 Krater – Epoche IV · m7 Zwei Armeen · m8 Glutsäule – „Ihr Befehl wird ausgeführt … von nun an treffe ich sie für alle.“ – „Noch nicht, Doktor.“
