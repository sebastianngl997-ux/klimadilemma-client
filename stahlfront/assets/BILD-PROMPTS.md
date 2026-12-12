# Stahlfront – Bild-Prompts für eine Bild-KI

Mit diesem Paket erstellt eine Bild-KI (z. B. ChatGPT/GPT-Image, Midjourney, Flux, Stable Diffusion, Ideogram) alle Grafiken für Stahlfront. Ich (Claude) baue die fertigen Bilder anschließend ins Spiel ein und animiere sie: drehen, Türme schwenken, Rückstoß, Rotoren, Kettenlauf, Bugwellen, Licht, Schatten, Teamfarben.

**So gehst du vor**
1. Pro Bild den **Stil-Block** (Abschnitt 1) und die passende **Bildzeile** aus der Liste zusammen in die Bild-KI kopieren.
2. Wenn die KI Referenzbilder annimmt (Bild-zu-Bild, „Image prompt", ControlNet): die passende Datei aus `assets/ref/` mitgeben. Sie zeigt die aktuelle Spielfigur in der richtigen Ansicht, Ausrichtung und den richtigen Proportionen. Die Bild-KI soll **Form und Blickwinkel übernehmen, aber alles schöner und detaillierter malen**. Schatten und Farben der Referenz ignorieren.
3. Bild mit dem **exakten Dateinamen** aus der Liste speichern (z. B. `unit_tank_hull.png`), alles in einen Ordner, und mir hochladen oder in `stahlfront/assets/` ablegen.
4. Ich schneide den Hintergrund frei, skaliere, färbe für alle vier Teamfarben um und baue alles ein. Fehlt ein Bild, nutzt das Spiel weiter die bisherige Zeichnung. Ihr könnt also Stück für Stück austauschen.

**Warum die Prompts auf Englisch sind:** Fast alle Bild-KIs halten sich an englische Anweisungen deutlich genauer.

**Wichtige technische Regeln (stehen schon im Stil-Block):**
- **Ansicht:** Einheiten streng von oben (Draufsicht), Gebäude schräg von oben (Dreiviertelansicht von Süden). So sind die Spielfiguren gebaut.
- **Ausrichtung:** Einheiten zeigen nach **rechts** (Osten). Ich drehe sie im Spiel in alle Richtungen.
- **Hintergrund:** einfarbig **Magenta #FF00FF**. Das stanze ich sauber aus. Kann die KI echte Transparenz (z. B. GPT-Image mit „transparent background"), ist das noch besser.
- **Teamfarbe:** Flächen, die Teamfarbe zeigen sollen (Paneele, Streifen, Flaggen), in **kräftigem Königsblau #2F6FE0**. Ich färbe sie dann für Rot, Gelb und Türkis um.
- **Keine Schlagschatten** auf dem Boden: Die setzt das Spiel selbst, passend zur Lichtstimmung.
- **Türme getrennt:** Bei Fahrzeugen und Schiffen mit drehbarem Turm brauche ich **zwei Bilder**, die Wanne ohne Turm (`_hull`) und den Turm allein (`_turret`). Der Turm muss genau in der Bildmitte drehen und das Rohr nach rechts zeigen.
- **Rotoren getrennt:** Hubschrauber ohne Rotorblätter malen. Den Rotor erzeuge ich als Bewegungsunschärfe.

---

## 1. Stil-Blöcke (immer vor die Bildzeile kopieren)

### 1a) Einheiten (Draufsicht)
```
Game sprite for a modern real-time strategy game, visual quality of high-end 2020s RTS games: detailed, realistic near-future military hardware, slightly stylized for readability, painterly PBR rendering. STRICT top-down orthographic view: camera looks straight down at 90 degrees, no perspective, no tilt. The object is centered, fills about 80% of the image, and points to the RIGHT (east). Light from the top-left, soft ambient occlusion, crisp clean edges, a silhouette that stays readable when shrunk to 48 pixels. NO shadow on the ground. Background: solid flat pure magenta #FF00FF, no gradient, no floor, no terrain, no text, no border. Team-color areas (side panels, stripes, markings) painted in saturated uniform royal blue #2F6FE0; use this blue ONLY for team-color areas. Weathered metal, panel lines, rivets, hatches, small realistic details. One single object. Square image 1024x1024.
```

### 1b) Gebäude (Dreiviertelansicht)
```
Building sprite for a modern real-time strategy game, visual quality of high-end 2020s RTS games: detailed, realistic near-future military base architecture, painterly PBR rendering. High-angle three-quarter view from the SOUTH: camera tilted about 55 degrees down, orthographic, no perspective distortion, the front facade faces the viewer and the roof is clearly visible. The building stands on a flat square concrete foundation plate that fills the full image width. Light from the top-left, soft ambient occlusion, crisp edges. NO ground shadow. Background: solid flat pure magenta #FF00FF, no terrain, no text, no border. Team-color areas (stripes, flags, roof markings) in saturated uniform royal blue #2F6FE0, used ONLY for team-color areas. Windows can glow warm yellow. One single building.
```

### 1c) Bau-Symbole / Vorschaubilder (Seitenleiste)
```
Build icon (cameo portrait) for a modern real-time strategy game sidebar, visual quality of high-end 2020s RTS games: dramatic three-quarter front view, cinematic rim lighting, painterly realistic illustration, subject centered and filling about 80% of the frame, dark olive-green to near-black vignette background, subtle blue team-color markings. No text, no frame, no logo. Image 1000x700 (aspect 10:7). All icons of the set share the same lighting, camera height and background.
```

### 1d) Gelände-Texturen
```
Seamless tileable ground texture for a top-down real-time strategy game, visual quality of high-end 2020s RTS games. STRICT top-down view, no perspective, no directional lighting, no shadows, no objects larger than small stones, gentle natural color variation, no visible repeating pattern, no text. Must tile perfectly on all four edges. Image 1024x1024.
```

### 1e) Einzelne Geländeobjekte (Bäume, Kristalle, Felsen)
```
Game sprite for a top-down real-time strategy game, visual quality of high-end 2020s RTS games, painterly realistic. View from directly above, slightly angled so volume is readable. Centered, fills about 80% of the image. NO ground shadow. Background: solid flat pure magenta #FF00FF. No text. Square image 1024x1024.
```

**Optional, Fraktions-Look** (an Einheiten- und Gebäude-Prompts anhängen, wenn ihr pro Fraktion eigene Bilder wollt; Dateinamen dann mit `_azur` oder `_glut` ergänzen):
- Azur-Allianz: `Faction style: sleek angular high-tech design, smooth armor surfaces, light grey-blue base paint, clean and precise.`
- Glut-Bund: `Faction style: rugged heavy armor plates, dark gunmetal with rust and soot, exhaust pipes, welded patches, aggressive brutal look.`

---

## 2. Einheiten (Stil-Block 1a + Zeile)

Spielgröße in Klammern (1 Feld = 1 Kachel). Vorlage jeweils `assets/ref/unit_<name>.png`.

### Infanterie (sehr klein im Spiel: nur Kopf und Schultern von oben, Waffe deutlich erkennbar)
| Datei | Bildzeile |
|---|---|
| `unit_rifle.png` | `Subject: a single infantry soldier seen from directly above, helmet and shoulders, holding an assault rifle pointing right, olive combat gear, blue shoulder patches.` |
| `unit_rocket.png` | `Subject: a single anti-tank infantry soldier from directly above, large rocket launcher tube over the right shoulder pointing right, helmet, backpack with spare rockets.` |
| `unit_eng.png` | `Subject: a single combat engineer from directly above, bright yellow hard hat, tool backpack, wrench in hand, utility vest.` |
| `unit_medic.png` | `Subject: a single field medic from directly above, white helmet with red cross, medical backpack, light uniform.` |
| `unit_flame.png` | `Subject: a single flamethrower trooper from directly above, heavy fuel tanks on the back, flamethrower nozzle pointing right, heat-resistant armor.` |

### Fahrzeuge
| Datei | Bildzeile |
|---|---|
| `unit_harv.png` | `Subject: armored ore harvester truck (about 1 x 0.7 tiles), tracked, large open cargo bin filled with glowing yellow-green crystals in the rear, mining drum with teeth at the front (right side), small cab.` |
| `unit_scout_hull.png` | `Subject: fast four-wheeled armored scout car hull WITHOUT turret, empty turret ring in the middle, sloped armor, big off-road wheels.` |
| `unit_scout_turret.png` | `Subject: ONLY a small machine-gun turret seen from above, barrel pointing right, rotation center exactly in the image center.` |
| `unit_tank_hull.png` | `Subject: main battle tank hull WITHOUT turret, empty turret ring in the middle, two wide tracks along the top and bottom edge, engine deck at the left (rear).` |
| `unit_tank_turret.png` | `Subject: ONLY a main battle tank turret seen from above with a long cannon barrel pointing right, rotation center exactly in the image center, commander hatch.` |
| `unit_heavy_hull.png` | `Subject: very large super-heavy tank hull WITHOUT turret, extremely thick armor plates, wide tracks, bulky, empty turret ring.` |
| `unit_heavy_turret.png` | `Subject: ONLY a massive heavy tank turret with TWIN parallel cannon barrels pointing right, seen from above, rotation center in the image center.` |
| `unit_arty.png` | `Subject: tracked self-propelled howitzer with a very long artillery barrel fixed pointing right, open crew compartment, stabilizer spades at the rear.` |
| `unit_amph_hull.png` | `Subject: amphibious tank hull WITHOUT turret, boat-shaped pointed bow at the right, tracks, flotation pontoons along the sides.` |
| `unit_amph_turret.png` | `Subject: ONLY a compact amphibious tank turret with medium cannon pointing right, rotation center in the image center.` |
| `unit_hover.png` | `Subject: military hovercraft troop transport, black rubber skirt around the edge, two large ducted fans at the rear (left), cabin with windows, small machine gun on top.` |
| `unit_mech.png` | `Subject: tracked armored recovery and repair vehicle, small crane boom pointing right with a hook, toolboxes, green repair cross marking on the roof.` |
| `unit_mlrs_hull.png` | `Subject: tracked multiple-rocket-launcher vehicle hull WITHOUT launcher, small cab at the right, empty launcher mount in the middle.` |
| `unit_mlrs_turret.png` | `Subject: ONLY a rectangular rocket launcher box with 2x3 rocket tubes, tube openings facing right, seen from above, rotation center in the image center.` |
| `unit_bm.png` | `Subject: six-wheeled ballistic missile launcher truck carrying one long white missile with a red nose cone lying along the vehicle, nose pointing right, cab at the right.` |
| `unit_bm_empty.png` | `Subject: the same six-wheeled missile launcher truck with an EMPTY launch rail (missile fired).` |

### Luft (ohne Rotorblätter, Draufsicht)
| Datei | Bildzeile |
|---|---|
| `unit_heli.png` | `Subject: attack helicopter seen from directly above WITHOUT rotor blades (only the rotor hub), slim fuselage, tandem cockpit at the right, stub wings with rocket pods, tail boom to the left.` |
| `unit_trans.png` | `Subject: tandem-rotor heavy transport helicopter seen from directly above WITHOUT rotor blades (two rotor hubs, front and rear), long boxy fuselage, cockpit at the right.` |
| `unit_jet.png` | `Subject: modern delta-wing interceptor fighter jet seen from directly above, nose pointing right, air-to-air missiles under the wings, glowing afterburner nozzle at the left.` |
| `unit_bomber.png` | `Subject: large strategic bomber seen from directly above, long straight wings, four jet engines, nose pointing right, bomb bay outline on the fuselage.` |

### Marine
| Datei | Bildzeile |
|---|---|
| `unit_boat_hull.png` | `Subject: small fast patrol gunboat hull seen from above, bow pointing right, small cabin, empty gun mount at the bow.` |
| `unit_boat_turret.png` | `Subject: ONLY a small naval machine-gun mount seen from above, barrel pointing right, rotation center in the image center.` |
| `unit_sub.png` | `Subject: modern attack submarine seen from directly above, mostly submerged dark hull visible just under the water line, conning tower in the middle, bow pointing right. Dark grey-black hull, small blue team markings on the tower.` |
| `unit_frig_hull.png` | `Subject: missile frigate hull seen from above, bow pointing right, radar dome and superstructure in the middle, empty launcher mount at the bow, helipad at the stern.` |
| `unit_frig_turret.png` | `Subject: ONLY a twin anti-air missile launcher seen from above, missiles pointing right, rotation center in the image center.` |
| `unit_dest_hull.png` | `Subject: destroyer warship hull seen from above, bow pointing right, superstructure with mast and radar, empty gun mounts at bow and stern.` |
| `unit_dest_turret.png` | `Subject: ONLY a single-barrel naval gun turret seen from above, barrel pointing right, rotation center in the image center.` |
| `unit_cruiser_hull.png` | `Subject: large battlecruiser hull seen from above, bow pointing right, massive superstructure in the middle, two empty main gun mounts (fore and aft).` |
| `unit_cruiser_turret.png` | `Subject: ONLY a heavy naval main gun turret with TWIN long barrels seen from above, barrels pointing right, rotation center in the image center.` |
| `unit_mship.png` | `Subject: huge missile battleship seen from above, bow pointing right, two large grids of vertical missile launch cells (front and rear), command tower in the middle.` |

---

## 3. Gebäude (Stil-Block 1b + Zeile)

Größe in Feldern (Breite x Tiefe). Bildformat: Breite = Felder x 400 px, Höhe = Tiefe x 400 px + 300 px für die Gebäudehöhe. Beispiel 3x3: 1200 x 1500. Vorlage: `assets/ref/bld_<name>.png`.

| Datei | Felder | Bildzeile |
|---|---|---|
| `bld_hq.png` | 3x3 | `Subject: construction yard / command HQ: large main building with control windows, a big yellow construction crane on the roof, landing pad with an H marking, team-color stripe.` |
| `bld_pow.png` | 2x2 | `Subject: power plant: block building with a lightning symbol, two cooling towers or turbine cylinders with light steam, power cables.` |
| `bld_ref.png` | 3x2 | `Subject: ore refinery: two large storage silos, processing hall, conveyor and an unloading ramp with yellow-black hazard stripes at the front for harvester trucks.` |
| `bld_bar.png` | 2x2 | `Subject: barracks: half-cylinder military tent hall (Quonset hut) of olive green corrugated metal, flag pole with a team-color flag, sandbags.` |
| `bld_fac.png` | 3x3 | `Subject: war factory: large industrial vehicle assembly hall with a big open garage door at the front, glowing interior, hazard stripes, exit ramp.` |
| `bld_rad.png` | 2x2 | `Subject: radar station: bunker building with a large radar dish on the roof (dish can also be a separate sprite, see below), antennas.` |
| `bld_rep.png` | 2x2 | `Subject: repair bay: round open service platform with a yellow cross marking, robotic repair arms, small control booth.` |
| `bld_tec.png` | 2x2 | `Subject: technology center: modern research building with a glowing cyan glass dome, antennas, sleek panels.` |
| `bld_yard.png` | 3x3 | `Subject: naval shipyard ON WATER: dry dock basin in the middle with water, two harbor buildings left and right, gantry crane spanning the dock. The base is water, not concrete.` |
| `bld_air.png` | 3x3 | `Subject: airfield: curved aircraft hangar with an open door, short runway with white dashes, small control tower with windows.` |
| `bld_sw.png` | 2x2 | `Subject: orbital cannon uplink: bunker with a large upward-facing emitter dish and a tall antenna, glowing blue energy core.` |
| `bld_oil.png` | 2x2 | `Subject: neutral oil derrick: steel drilling tower, pumpjack, storage tank, rusty industrial look. Use neutral grey instead of team color.` |
| `bld_wall.png` | 1x1 | `Subject: one segment of thick reinforced concrete wall block, yellow-black hazard stripe at the base.` |
| `bld_mg_base.png` | 1x1 | `Subject: round sandbag-and-concrete machine-gun bunker base WITHOUT gun, octagonal concrete top.` |
| `bld_tur_base.png` | 1x1 | `Subject: octagonal concrete gun emplacement base WITHOUT turret.` |
| `bld_sam_base.png` | 1x1 | `Subject: round concrete anti-air launch pad base WITHOUT launcher, yellow dashed ring marking.` |
| `bld_rkt_base.png` | 1x1 | `Subject: square armored rocket battery base WITHOUT launcher.` |
| `bld_plas.png` | 1x1 | `Subject: plasma tower: tall metal coil tower with copper windings on a round base and a large glowing violet energy sphere at the top.` |
| `bld_cbat_base.png` | 2x2 | `Subject: heavy fortress artillery bunker base WITHOUT gun, thick concrete walls, ammunition hatches.` |

### Drehbare Gebäudeteile (Stil-Block 1a, also Draufsicht, Rohr nach rechts, Drehpunkt in der Bildmitte)
| Datei | Bildzeile |
|---|---|
| `bld_mg_turret.png` | `Subject: ONLY a bunker machine-gun with small armored shield, pointing right.` |
| `bld_tur_turret.png` | `Subject: ONLY a heavy defensive cannon turret with long barrel, pointing right.` |
| `bld_sam_turret.png` | `Subject: ONLY a twin anti-air missile launcher with two white missiles with red tips, pointing right.` |
| `bld_rkt_turret.png` | `Subject: ONLY a double rocket pod launcher (two boxes with 2 tubes each), pointing right.` |
| `bld_cbat_turret.png` | `Subject: ONLY a huge fortress cannon turret with a very long barrel, pointing right.` |
| `bld_rad_dish.png` | `Subject: ONLY a large radar dish seen from above, rotation center in the image center.` |

---

## 4. Bau-Symbole für die Seitenleiste (Stil-Block 1c + Zeile)

Für **jede** Einheit und **jedes** Gebäude aus Abschnitt 2 und 3 ein Symbol mit dem Dateinamen `icon_<name>.png`, z. B. `icon_tank.png`, `icon_hq.png`. Bildzeile jeweils:
```
Subject: <dieselbe Beschreibung wie in Abschnitt 2/3, aber als vollständiges Objekt mit Turm, schräg von vorne gesehen>.
```
Dazu zwei Sondersymbole:
- `icon_age2.png`: `Subject: a glowing golden roman numeral II emblem on a dark steel badge, industrial gears in the background.`
- `icon_age3.png`: `Subject: a glowing golden roman numeral III emblem on a dark steel badge, futuristic circuitry in the background.`

Tipp: Gerade bei Symbolen ist ein einheitlicher Look wichtiger als jedes einzelne Bild. Zuerst 3–4 Symbole machen, das beste als Stil-Referenz („style reference") für alle weiteren verwenden.

---

## 5. Gelände (Stil-Block 1d bzw. 1e)

Je Thema (Grasland, Wüste, Winter) ein Satz. Dateiname `ter_<thema>_<art>.png`.

| Datei | Bildzeile |
|---|---|
| `ter_gras_ground.png` | `Subject: lush temperate grassland with short grass, small clover patches and tiny pebbles.` |
| `ter_gras_dirt.png` | `Subject: trampled brown dirt and gravel path ground with tire marks.` |
| `ter_gras_rock.png` | `Subject: grey rocky cliff plateau surface, cracked stone, lichen.` |
| `ter_wueste_ground.png` | `Subject: warm desert sand with fine ripples.` |
| `ter_wueste_dirt.png` | `Subject: hard cracked dry clay desert ground.` |
| `ter_wueste_rock.png` | `Subject: red-brown sandstone rock plateau surface.` |
| `ter_winter_ground.png` | `Subject: fresh snow cover with subtle wind patterns.` |
| `ter_winter_dirt.png` | `Subject: muddy slush with frozen tire tracks.` |
| `ter_winter_rock.png` | `Subject: dark grey frozen rock with ice and snow in the cracks.` |
| `ter_water_deep.png` | `Subject: deep blue-green ocean water surface from above, gentle waves, no foam.` |
| `ter_water_shallow.png` | `Subject: shallow clear coastal water over sand, light caustics.` |

Einzelobjekte (Stil-Block 1e):
| Datei | Bildzeile |
|---|---|
| `obj_tree_1.png` … `obj_tree_4.png` | `Subject: a single leafy deciduous tree crown seen from above, round, dense foliage.` (für Winter: `snow-covered pine tree`, für Wüste: `palm tree`; Dateinamen `obj_tree_winter_1.png` usw.) |
| `obj_rock_1.png` … `obj_rock_3.png` | `Subject: a single boulder cluster.` |
| `obj_ore_1.png` … `obj_ore_3.png` | `Subject: a small cluster of glowing yellow-green crystal shards growing out of the ground, sharp facets, inner glow.` |
| `obj_ore_rich_1.png` … `obj_ore_rich_3.png` | `Subject: a small cluster of glowing ice-blue rare crystal shards, sharp facets, strong inner glow.` |
| `obj_crater.png` | `Subject: a scorched shell crater decal with burned earth, seen from directly above, edges fade out softly.` |

---

## 6. Menü und Atmosphäre

| Datei | Prompt (eigenständig, ohne Stil-Block) |
|---|---|
| `ui_keyart.png` | `Epic key art for a dark modern real-time strategy game called STAHLFRONT: a battlefield at dusk, blue-marked tanks and helicopters clashing with red-marked heavy armor, burning refinery in the background, glowing crystals in the foreground, cinematic, dramatic smoke and light, wide 16:9, 2560x1440, no text.` |
| `ui_logo.png` | `Game logo text "STAHLFRONT", heavy brushed steel letters with battle damage and a subtle orange glow behind, centered, on solid magenta #FF00FF background, 2000x600.` |
| `ui_fac_azur.png` | `Military faction emblem for "Azur-Allianz": a blue shield with stylized silver wings and a star, clean modern vector-like heraldry, on solid magenta #FF00FF, 1024x1024, no text.` |
| `ui_fac_glut.png` | `Military faction emblem for "Glut-Bund": a dark iron cogwheel with a glowing red-orange ember flame in the center, rugged heraldry, on solid magenta #FF00FF, 1024x1024, no text.` |

---

## 7. Andere Wege zu besseren Grafiken

Ehrliche Einschätzung, was jeweils taugt:

1. **Bild-KI mit diesem Paket.** Stärke: wunderschöne Gebäude, Gelände, Symbole, Menübilder. Schwäche: Bild-KIs halten die **exakte Draufsicht**, den **gleichen Maßstab** über viele Bilder und **getrennte Türme** oft nicht sauber ein. Rechnet bei Einheiten mit mehreren Versuchen pro Bild. Die Referenzbilder in `assets/ref/` helfen dabei stark (Bild-zu-Bild bzw. ControlNet in Stable Diffusion/Flux).
2. **Ich baue echte 3D-Modelle (Three.js/WebGL) und rendere daraus die Spielfiguren.** Ganz ohne externe Werkzeuge. Vorteile: perfekte Draufsicht, echte Beleuchtung, jede Drehrichtung, Türme und Rotoren automatisch richtig, alle Einheiten im selben Stil. Optik eher „sauberes Low-Poly-3D" wie die Remaster-Einheiten, weniger gemalt. Das ist der verlässlichste Weg, den ich selbst gehen kann.
3. **Freie Grafikpakete (CC0), z. B. von Kenney oder OpenGameArt.** Schnell und lizenzfrei, aber es gibt selten alle Einheitentypen im selben Stil. Welche Pakete genau passen, müsste ich erst prüfen.
4. **Empfehlung: Mischung.** Gebäude, Gelände, Bäume, Kristalle, Bau-Symbole und Menübilder per Bild-KI (dort ist sie unschlagbar). Fahrzeuge, Schiffe und Flugzeuge als 3D-Modelle von mir (dort zählt Konsistenz beim Drehen). Infanterie kann bei beiden Wegen klappen.

## 8. Checkliste für die Abgabe
- Dateinamen exakt wie in den Tabellen, alles PNG.
- Hintergrund Magenta #FF00FF (oder echte Transparenz).
- Teamfarben-Flächen in Königsblau #2F6FE0.
- Einheiten zeigen nach rechts, Türme drehen in der Bildmitte.
- Keine Bodenschatten, kein Text im Bild.
- Lieber zuerst ein kleines Probepaket (z. B. `unit_tank_hull`, `unit_tank_turret`, `bld_fac`, `icon_tank`, `ter_gras_ground`). Ich baue es ein, ihr schaut es euch im Spiel an, dann geht es in Serie.
