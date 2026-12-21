# Textur-Prompts (Gemini) – Kommando & Kontrolle

Stand: 21.12.2026. Diese Datei wird nicht mit dem Spiel ausgeliefert.

## So geht's

- Pro Prompt **2–4 Varianten** erzeugen und als ZIP schicken. Ich schneide zu, kachle nahtlos nach, passe die Farben an und baue sie ein.
- **Flächentexturen** (Boden, Wasser, Plateau) müssen **senkrecht von oben** aufgenommen sein: ohne Perspektive, ohne Horizont, ohne Schatten von großen Objekten. Licht kommt weich von **oben links**.
- **Streifen** (Klippenwand, Schaumlinie) bitte im angegebenen **Querformat**.
- **Freisteller** (Kielwasser, Bugwelle, Gischt) bitte auf **reinem Magenta (#FF00FF)** – das hat bei Felsen und Bäumen gut funktioniert.
- Gemini kann Kacheln nicht garantiert nahtlos machen. Das ist nicht schlimm: Ich mache sie selbst nahtlos (Offset und Überblenden). Wichtig ist, dass es **keine großen Einzelmotive** gibt. Ein einzelner großer Stein wäre beim Kacheln als Wiederholung sichtbar.
- Ich weiß noch nicht sicher, ob Gemini bei „top-down“ zuverlässig ohne Perspektive arbeitet. Wenn ein Bild schräg wirkt, bitte „perfectly flat orthographic top-down scan“ verstärken.

Gemeinsamer Stilzusatz, an jeden Prompt anhängen:

> photorealistic game texture, real-time strategy game, high detail but calm, no text, no logo, no watermark, no border, even soft lighting from top left

---

## 1. Boden (je Thema, nahtlos)

**1a Wüste**
> seamless tileable ground texture, orthographic top-down view of dry desert sand and compacted dirt, subtle wind ripples, scattered tiny pebbles, warm ochre and beige tones, no large rocks, no plants, square 1:1

**1b Grasland**
> seamless tileable ground texture, orthographic top-down view of short dry steppe grass mixed with patches of bare brown earth, small clover and weeds, muted olive green, no flowers, no large stones, square 1:1

**1c Winter**
> seamless tileable ground texture, orthographic top-down view of trampled old snow over frozen earth, patches of grey gravel and dead grass showing through, cold blue-white light, no footprints, square 1:1

**1d Variante „Kies/Fahrspuren“ (für Pfade und Bauplatz-Ränder, je Thema eine)**
> seamless tileable texture, orthographic top-down view of packed gravel and dirt with faint tire and tank track marks running horizontally, [desert ochre | steppe brown | snowy grey], square 1:1

## 2. Plateau-Oberfläche (oben auf den Felsplateaus)

> seamless tileable texture, orthographic top-down view of a weathered flat sandstone plateau surface, cracked rock slabs with thin sand drifts in the cracks, sparse dry tufts, [desert ochre | grey-green lichen | snow dusted], square 1:1

## 3. Klippenwand (senkrechte Felswand, waagerecht kachelbar)

> horizontally seamless rock cliff face texture, front view of a vertical sandstone cliff wall, layered horizontal strata, vertical cracks and fractures, small ledges, debris at the bottom edge fading into sand, [warm ochre desert | grey granite with moss | grey rock with snow on ledges], wide panorama 4:1

Variante „Kante oben“ (der obere Rand, wo das Plateau in die Wand übergeht):
> horizontally seamless texture strip, top edge of a rock cliff seen from slightly above, broken rim of the plateau with loose stones and overhanging sand, transparent sky replaced by solid magenta #FF00FF above the rim, wide 6:1

## 4. Wasser (nahtlos)

**4a Tiefes Wasser (Meer, Binnensee)**
> seamless tileable water texture, orthographic top-down view of deep open sea, small calm wind waves, dark teal blue, gentle specular glints, no foam, no boats, no shore, square 1:1

**4b Flaches Küstenwasser**
> seamless tileable water texture, orthographic top-down view of shallow clear coastal water over sandy bottom, light turquoise, visible sand ripples and a few stones under water, soft caustics, square 1:1

**4c Fluss**
> seamless tileable texture, orthographic top-down view of a muddy river, brownish green water, subtle flow streaks running horizontally, square 1:1

## 5. Ufer und Schaum

**5a Schaumlinie am Ufer (waagerecht kachelbar)**
> horizontally seamless strip of white sea foam where small waves wash onto a beach, top-down view, lacy foam pattern fading out on both long edges, isolated on solid magenta #FF00FF background, wide 6:1

**5b Brandung an Felsen**
> horizontally seamless strip of white surf and spray breaking against dark rocks, top-down view, isolated on solid magenta #FF00FF background, wide 6:1

**5c Nasser Sandstreifen (Übergang Strand → Wasser)**
> horizontally seamless strip, top-down view of wet dark sand at the waterline with thin foam lines and small puddles, wide 6:1

## 6. Kielwasser und Bugwelle (bewegte Schiffe)

Im Spiel sind schon Kielwasser und Bugwelle aus gezeichneten Linien eingebaut. Mit echten Bildern sieht es besser aus.

**6a Kielwasser**
> top-down view of the white foam wake trail behind a moving ship, V-shaped spreading wake lines and a turbulent white propeller trail in the middle, the ship itself is NOT visible, the wake starts at the right edge and fades out to the left, isolated on solid magenta #FF00FF background, wide 3:1

**6b Bugwelle**
> top-down view of a bow wave, white foam splitting in a V around an invisible ship bow pointing right, short and compact, isolated on solid magenta #FF00FF background, square 1:1

**6c U-Boot unter Wasser (Periskop-Spur)**
> top-down view of a thin white foam trail and tiny spray behind a submarine periscope, very small and subtle, isolated on solid magenta #FF00FF background, wide 4:1

## 7. Straßen und Beton

**7a Asphalt**
> seamless tileable texture, orthographic top-down view of old cracked asphalt road surface, faded patches, sand blown onto the edges, square 1:1

**7b Betonplatten (Bauplatz)**
> seamless tileable texture, orthographic top-down view of square concrete slabs with expansion joints, oil stains and tire marks, weathered grey, square 1:1

## 8. Boden unter Kristallfeldern

> seamless tileable texture, orthographic top-down view of scorched cracked earth infused with faint glowing [golden | blue] mineral veins, small crystal shards in the cracks, square 1:1

---

### Kann ich das teilweise selbst?

Teilweise ja. Über ambientCG und Poly Haven (bei uns freigeschaltet) kann ich echte Foto-Texturen laden, z. B. Sand, Kies, Felswand, Asphalt und Beton. Die sind gratis und frei nutzbar (CC0). Sie wirken aber fotografisch-nüchtern und nicht so „gemalt-realistisch“ wie die Gemini-Bilder. Für **Wasser, Schaum, Kielwasser und Kristallboden** gibt es dort nichts Passendes, deshalb sind diese Prompts die wichtigsten.
