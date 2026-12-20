# Reel-Bauanleitung wattkumpel (Stand 18.12.2026, v7)

Diese Anleitung gilt für jedes Tool und jede KI, die Reels für dieses Projekt baut. Sie reicht ohne Rückfragen. Wenn eine Regel fehlt oder unklar ist: nicht raten, sondern Jannik fragen.

**Rangfolge bei Widersprüchen:** 1. diese Datei · 2. `MACHART-REGELN.md` (Animationswerte, Szenenraster) · 3. Vorlage `reel01-neu/` (Look, Code-Aufbau).
`vorlage/` und `wattkumpel-reel01-ostwest.mp4` sind **veraltet** (alter Look). Nicht als Vorlage nutzen.

---

## 1. Ordnerstruktur

```
reels/
├─ REEL-BAUANLEITUNG.md        ← diese Datei
├─ MACHART-REGELN.md           ← Szenenraster + Animationswerte (nur Machart, keine fremden Farben/Schriften)
├─ serienplan/
│   ├─ reel-serienplan-60-tage.xlsx / .csv   ← Was wann kommt (68 Reels)
├─ reel01-neu/                 ← VORLAGE (Reel „Ost-West“, Mythos 1/14)
│   ├─ build.py                ← erzeugt index.html (Szenen, Timings, Panels)
│   ├─ index.html              ← fertige Seite mit GSAP-Timeline
│   ├─ render.js               ← Bild-für-Bild-Render (Puppeteer + Chrome)
│   ├─ mix3.py                 ← Ton-Mix (Stimme + Claim + reduzierte Effekte, Ziel −14 LUFS)
│   ├─ gsap.min.js             ← GSAP 3, lokal
│   ├─ fonts/                  ← Unbounded + Manrope (lokal, local.css)
│   ├─ sfx/                    ← feste Effekt-Bibliothek (nie neu erzeugen)
│   ├─ plate.png               ← KI-Plan (Draufsicht) des Reels
│   ├─ clip/                   ← Einzelbilder des KI-Clips (0001–0151.jpg)
│   ├─ assets/img1.png, img2.png ← wiederverwendbare KI-Fotos (Haus, Küche)
│   ├─ voice.mp3               ← Stimme, schon auf 1,12× beschleunigt
│   ├─ claim3.mp3              ← PFLICHT-Schluss „Dein Wattkumpel. Ehrlich gerechnet.“ (Jasin, 1,12×, 2,59 s)
│   ├─ voice3.mp3              ← Stimme Reel 1 v7
│   └─ claim.mp3, claim2.mp3   ← veraltet
├─ stiltest/                   ← Stiltests A/B (nur Referenz)
└─ wattkumpel-reel01-ostwest-v7.mp4   ← aktuelle Referenz (Einstieg mit Kontext, präzise Sätze, Destatis-Quelle, 49 s)
```

Neues Reel = neuer Ordner `reels/reelNN-<thema>/`, Inhalt von `reel01-neu/` kopieren, dann anpassen.
Fertige Datei: `reels/wattkumpel-reelNN-<thema>.mp4`.

---

## 2. Look (Design-Tokens)

| Rolle | Wert |
|---|---|
| Format | 1080 × 1920, 9:16, 30 fps, 28–42 s |
| Rahmen | Nachtgrün `#062118` vollflächig bis zum Rand, darin weiße Karte `inset: 34px; border-radius: 56px` |
| Hintergrund Karte | Weiß `#FFFFFF` |
| Schrift/Text | Nachtgrün `#062118` |
| Akzent für Wörter | Grün `#17955A` (1 Akzentwort pro Szene) |
| Akzent für Flächen | Mint `#3DDC97` (nur Flächen, Balken, Stempel, Zahlen-Kreise; nie als Textfarbe auf Weiß) |
| Schrift A (Zeile A) | **Unbounded** 800, VERSALIEN, auto-fit auf max. ~950 px Breite |
| Schrift B (Zeile B) | **Manrope** 500 (Akzentwort 600), gerade, klar, dünner als Schrift A, klein geschrieben, endet mit Punkt. **Keine Serifenschrift.** |
| Kicker | Unbounded 700, 37 px, Sperrung .05em, Grün, z. B. „MYTHOS ODER WAHRHEIT?“ (gut lesbar, nicht klein) |
| Folgen-Badge | Nachtgrüne Pille oben rechts „1/14“ + Fortschrittsleiste darunter |
| Quelle | Unbounded 500, 18 px, Grau `#7a8a80`, klein im Bild, immer wenn eine Zahl gezeigt wird |
| KI-Hinweis | kleine Pille „KI-ILLUSTRATION“ / „KI-CLIP“ im Bild |
| Fotos/Clips | im Fenster mit weißem Rand (abgerundet 40 px), nie randlos |
| Stempel | Logo (negativ) + Mint-Pille „EHRLICH GERECHNET.“ auf nachtgrünem Schleier |

Fremde Farben, Schriften, Logos oder Slogans (auch aus dem Machart-Beispiel) sind verboten.

---

## 3. Grafik-Stil „B“: KI-Plan + Code (entschieden 18.12.)

- Basis ist ein **KI-Plan in Draufsicht** im Stil eines Landschaftsarchitektur-Plans: sehr detailliert, mit Ziegeln, Bäumen, Schatten und Rasenstreifen. Erzeugt mit Higgsfield `seedream_5_5`, 9:16 (1,5 Credits).
- **Alles, was eine Information trägt, kommt aus dem Code und nie aus dem Bild:** Module, Zähler, Labels, Sonne, Pfeile, Zahlen, Kompass.
- Kamera: SVG-Gruppe `#world` mit `translate/scale` (Werte in `cam`), Fahrten langsam (sine/power2).
- Module: Raster aus Code (`grid()` in build.py), Hindernisse wie Kamine aussparen, Drop-in mit `back.out`.
- Labels: Plan-Stil (Punkt, Linie zeichnet sich, weiße Box mit Kicker + Manrope-Zeile).

**Prompt-Vorlage KI-Plan** (anpassen, Kernsätze behalten):
```
Modern digital landscape architecture plan rendering, strict orthographic top-down view from directly above, north is up, of a German single-family house on a rectangular plot, clean professional presentation style like a competition board. The house roof seen from directly above: a simple gable roof with ONE straight ridge running exactly vertically through the middle, a plain left roof half and a plain right roof half of equal size, both completely covered with detailed individual anthracite clay roof tiles in neat rows, absolutely no skylights, no roof windows, no dormers, no solar panels, only one small brick chimney. Around: terrace, wooden deck, stepping-stone path, lawn with mowing stripes, large deciduous trees with fine branch structure, shrubs, grasses, perennial beds, soft realistic shadows. Highly detailed, white background around the plot, crisp thin lines, natural greens, no text, no labels, no people, no cars.
```

**Plan-Prüfung vor dem Einsatz (Pflicht):** Norden oben · Dachachse passt zum Thema · keine Schrift · keine Fantasie-Elemente (Dachfenster, Doppel-Kamine, schiefe Geometrie). Ist etwas falsch, neu erzeugen. Danach die Dachkoordinaten (L0, RID, R1, T, B, Hindernisse) per Gitter-Ausschnitt messen und in `build.py` eintragen.

---

## 4. Datenregeln (Pflicht)

1. **Keine Zahl ohne Quelle.** Jede Zahl im Bild oder im Sprechtext braucht eine belegte Quelle, und die Quelle steht klein im Bild.
2. Quellen: PVGIS-API (EU, `re.jrc.ec.europa.eu/api/v5_3/PVcalc`, nur serverseitig), DWD Open Data, Destatis (Strompreise), Bundesnetzagentur, Landesrecht und Förderdatenbanken. Platzhalter `[X]` im Serienplan immer frisch berechnen.
3. Belegte Werte (Stand 18.12.2026, v7):
   - PVGIS 5.3, 30° Neigung, 1 kWp, 14 % Verluste, in kWh/kWp/Jahr: Hamburg Süd 979 / Ost 798 / West 784 · Frankfurt 1.074 / 883 / 863 · München 1.130 / 907 / 905. Ost-West liegt damit **19–20 % unter Süd**.
   - Destatis 1. Hj. 2026: Haushaltsstrom im Schnitt **37,97 ct/kWh** (BNetzA Monitoringbericht 2026, Stichtag 1.4.2026: 37,96 ct/kWh).
4. **Keine unbelegten Behauptungen** wie „dauert 10 Minuten“ oder „spart 2.000 €“. Lieber weglassen.
5. **Hersteller-Folgen:** gute Hersteller hervorheben, andere nicht schlechtreden. Nur belegte Muster mit Quelle.
6. **„Probier's selbst (Website)“-Folgen** erst bauen, wenn das Feature live ist. Nur echte Screen-Recordings, keine abweichenden Mockups.
7. Zahlen im Bild als Ziffern, im Sprechtext ausgeschrieben.

---

## 5. Stimme und Skript

- **EINSTIEG MIT KONTEXT (Jannik 18.12., 15:33):** Wer das Reel zufällig sieht, muss im ersten Satz wissen, worum es geht. Immer Thema + Gegenstand nennen: „Ost-West-Dach bei einer PV-Anlage? Lohnt sich nicht, heißt es oft.“ statt „Ost-West lohnt sich nicht?“. Hook-Text im Bild genauso („PV AUF OST-WEST: / LOHNT SICH NICHT?“).
- **Präzise, nicht abgehackt:** Jede Aussage kurz, aber vollständig und genau (wer, was, im Vergleich zu was). Ein Satz reicht, wenn er präzise ist. Beispiel: „Eine Ost-West-Anlage bringt rund zwanzig Prozent weniger Ertrag als eine Anlage nach Süden.“ Auch der Ausblick ist ein ganzer Gedanke („Morgen rechne ich NRW durch: Wie viel Solarstrom bringt ein Dach dort wirklich?“).
- **Länge (Stand Serienplan 19.12., IG-viral-Prüfung):** Standard 50–60 s, Müller und „Kumpel rechnet nach“ 60–75 s, Endcard max. 10 % der Länge. Hook trotzdem in den ersten 2 s.
- **Hook zweigeteilt:** gesprochen = ganzer erster Satz mit Kontext (Serienplan-Spalte „Hook gesprochen“); im Bild = knappe Pille, max. 6 Wörter, ab Sekunde 0 („Hook im Bild“). Keine Zahl im Hook → Zahl spätestens in Szene 2. Auflösung bis ca. Sekunde 25. Vor dem Claim eine echte Frage an die Community. Das erste Bild bewegt sich schon (Kamerafahrt, kein KI-Video). Details: Spalten „Formel (IG-viral)“ und „Prüfbefund IG-viral“, Swipe-File `serienplan/swipe-file.md`.

- ElevenLabs, Modell `eleven_v4`, Stimme **Jasin** `k3kyDWWXxmwnxRm4FoHH`, 1 Take.
- Danach mit ffmpeg auf **1,12×** beschleunigen: `ffmpeg -i raw.mp3 -af atempo=1.12 voice.mp3`. Die Wort-Zeitmarken von ElevenLabs werden **durch 1,12 geteilt**, das sind dann die Szenen-Timings.
- Ton: per Du, locker, ehrlich, wie ein erfahrener Typ aus der PV-Branche. **Keine Füllwörter** („ne?“, „ähm“, „halt“, „bla bla“). Kein Werbeton.
- **Ton-Regel „unabhängig, ohne Druck“ (Jannik 18.12., 14:17):** Es darf sich nie wie ein Werbefilm anhören. Die Unabhängigkeit zeigt sich in der **Art** der Formulierung, nicht in Beteuerungen. Also NICHT „wir sind unabhängig“ oder „wir wollen dir nichts verkaufen“ sagen. Stattdessen:
  - Nachteil zuerst und ehrlich nennen („Klar: rund 20 % weniger Ertrag.“), dann erst das Aber.
  - Nüchtern statt absolut: „Stimmt so nicht ganz.“ statt „Falsch!“; keine Superlative, kein „unbedingt“, „jetzt zuschlagen“, „lohnt sich immer“.
  - Offen sagen, wenn etwas nicht passt: „Manchmal lohnt es sich auch nicht. Gut zu wissen, bevor du unterschreibst.“ Das gehört in jedes Reel, in dem es zutrifft.
  - Den Zuschauer selbst entscheiden lassen: „rechnen lassen“, „prüfen“, „schauen“ statt „kauf“, „hol dir“, „sichere dir“.
  - Keine Dringlichkeit, keine Preise als Lockmittel, keine Herstellernamen als Empfehlung ohne Beleg.
  - **Hook vs. Ton:** Der Hook (0–2 s) darf zuspitzen, muss aber wahr oder als Frage formuliert sein und spätestens bis Sekunde 8 aufgelöst werden (Hooks: Serienplan, Spalte „Hook NEU“). Ab Sekunde 3 gilt der ruhige, ehrliche Ton.
- Kurze Sätze (max. ~12 Wörter), 55–80 Wörter für 30–45 s.
- Tags sparsam: nur `[short pause]` vor Ausblick und vor Schluss-Satz.
- Aufbau: Hook → Problem-Zahl → Lösung → 3 Schritte → Ausblick („Morgen: …“ laut Serienplan) → Schluss-Satz.
- **FESTE REGEL (Jannik 18.12.): Jedes Reel endet gesprochen mit „Dein Wattkumpel. Ehrlich gerechnet.“** Datei `claim3.mp3` (Jasin, 1,12×, 2,59 s; „Wattkumpel“ ab 0,36 s, „Ehrlich“ ab 1,41 s). Fest, nicht neu erzeugen, nicht ins Skript schreiben, nicht umformulieren. (Auf dem Stempel steht weiter nur „EHRLICH GERECHNET.“ + Logo.)

---

## 5b. Quellen (Jannik 18.12., 15:39, PFLICHT)

- **Jedes Reel ist mit Daten belegt. Nichts ausdenken.** Gibt es für eine Zahl keine unabhängige Quelle, wird die Aussage zur Frage oder fliegt raus.
- **Nur unabhängige Quellen**, die nichts verkaufen: Fraunhofer ISE / Energy-Charts, HTW Berlin (Unabhängigkeitsrechner, Stromspeicher-Inspektion), PVGIS (EU-Kommission, JRC), DWD, Verbraucherzentrale, Bundesnetzagentur, Destatis, KfW/BAFA, Stiftung Warentest, ADAC, Kiwa PVEL, Gesetzestexte.
- **Nicht als Quelle:** Hersteller, Installateure, Vertriebe, Vergleichsportale, **Verbände (auch BDEW, BSW)**.
- Quelle klein im Bild bei jeder Zahl (`QUELLE: …, Stand`). Im Serienplan Spalte „Beleg geprüft?“ vor dem Posten auf „ja“ (Link + Stand-Datum notieren).
- Reel 1: Ertrag Ost-West vs. Süd = PVGIS (EU-Kommission, JRC); Strompreis = Destatis, Ø 37,97 ct/kWh im 1. Halbjahr 2026 (https://www.destatis.de/DE/Presse/Pressemitteilungen/2026/09/PD26_345_61243.html). „Fast doppelt so viele Module“ = einfache Geometrie (2 Dachseiten statt 1), keine externe Zahl.

## 5c. Sprach-Kanäle (Russisch, ab 18.12.)

- Gleiche Optik, gleiche Stimme (Jasin, eleven_v4 spricht Russisch), Bildtexte übersetzt. Vorlage: `reel01-ru/` (build.py mit kyrillischen Schriften `fonts/cyr.css`, sonst fallen Unbounded/Manrope auf eine Ersatzschrift zurück).
- Hook nennt **Deutschland** („… в Германии?“, Kicker „ГЕРМАНИЯ · …“), damit die Reichweite bei Russischsprachigen in Deutschland landet.
- Russische Wörter sind länger: Headline 96 px statt 124 px, Hook 62 px dreizeilig, Kicker 30 px. Standbilder auf Überlauf prüfen.
- Claim gesprochen: „Твой Ваттку́мпель. Честно посчитано.“ (claim_ru.mp3), Stempel „ЧЕСТНО ПОСЧИТАНО.“, Logo bleibt.
- Jede Übersetzung vor dem Posten gegenlesen lassen (Tabelle DE/RU je Reel, z. B. `ru/UEBERSETZUNG-reel01-zum-gegenlesen.md`).

## 6. CTA- und Serienregeln

- **Schluss-Satz ist NICHT fix.** Er wird je Reel passend formuliert und steht im Serienplan (Spalte „Schluss-Satz / CTA“).
- CTA-Typ wechselt: **merken** (Checklisten, Angebote) · **teilen** („Schick das jemandem mit …“) · **folgen** (bei Themen, die man nicht speichert).
- Auf dem Bildschirm steht der Schluss-Satz als nachtgrüne Pille, Akzentwort in Mint, mit Icon.
- **Ausblick** auf die Folge vom nächsten Tag, immer laut Serienplan („Morgen: …“), 2–5 s, mit großer Zahl oder großem Wort.
- Badge „Folge x/y“ + Fortschrittsleiste (Breite = x/y).
- Jeden Tag ein Post. Sonntags abends kommt das Extra „Probier's selbst (Website)“ dazu.

---

## 6b. Lesbarkeit und Tempo (Jannik 18.12., 13:40, gilt vor MACHART-REGELN)

- **Ruhiger animieren:** Einflüge 0,65–0,8 s (statt 0,3–0,5 s), Raus 0,35 s. Jeder Text steht nach dem Einflug mindestens 1,2 s ruhig da.
- **Wenig Text, große Wörter:** pro Szene nur Zeile A (Unbounded, groß) und optional Zeile B (Manrope, 1–3 Wörter, mind. 70 px). Keine erklärenden Nebensätze und keine Kleintexte wie Beschriftungen mit Einheiten oder Untertitel-Zeilen.
- **Erklären per Animation:** Balken, Zähler, Module, Sonne, Wischer zeigen den Rest. Labels im Plan sind höchstens ein Wort (z. B. „OST“ / „WEST“).
- **Wenig Effekt-Getöse (Jannik 18.12., 13:57):** keine Bounces, kein Wackeln, keine Sprünge bei Zahlen und Text. Einflüge ruhig: von unten mit expo.out oder von links. Nur der Stempel darf aufprallen.
- **Sounds sparsam:** höchstens ca. 10 Effekte pro Reel, nur an Schlüsselmomenten (große Zahl, Wischer, Ausblick, Schluss). Keine Whooshes bei jedem Szenenwechsel. Pegel 2 dB leiser als in der Tabelle unten (slam −18, pop −20, tick −22, wisch −22).
- **Einzige erlaubte Kleinschrift:** die Quelle, so kurz wie möglich („QUELLE: PVGIS (EU)“), dazu Kicker, Badge und KI-Hinweis.

## 7. Timeline-Aufbau (GSAP)

- Eine HTML-Seite, **eine** `gsap.timeline({paused:true})`, registriert in `window.__timelines = [tl]`.
- `window.__seek(t)` setzt die Zeit und alle Zähler, Clip-Frames und die Körnung (siehe Vorlage). Gerendert wird nur über `__seek`, ohne Echtzeit und ohne `requestAnimationFrame`.
- Startzustände per CSS setzen (`display:none` für alles, was später kommt). `fromTo` mit `immediateRender:false`, wenn es erst später startet.
- **Bild 0 = Hook:** Kicker, Badge, Zeile A und der Plan sind bei t=0 sichtbar.
- Szenenwechsel als harte Schnitte oder Masken (Kreis-Wipe, Inset-Wipe). **Keine Fades.**
- Mindestens 3 Einflug-Typen: `inRise`, `inDrop`, `inSlam`, `inSqueeze`, `serIn`, raus mit `outUp` oder `outFall` (Werte in MACHART-REGELN.md §4).
- Hintergrund bewegt sich immer: 2 Mint-Blobs, Raster driftet, Lichtstreifen, Körnung springt, Geister-Zahl je Szene.
- Text-Sicherheitszone: x 70–1010, y 220–1540.

**Szenen-Raster (Vorlage, ~33 s):**
1. Hook (0 s): „NUR SÜDEN?“ + „falsch gedacht.“, Plan in Totale
2. Problem-Zahl im Vollbild: „−20 %“ zählt hoch, Balken Süd vs. Ost-West, Quelle
3. Lösungsgrafik: Kreis-Wipe auf den Plan, Sonne Ost→West, Licht wandert, Module fallen aufs Dach, Labels, Zähler
4. Foto/Clip im weißen Rahmen (Kreis-Öffnung) + Pille
5. Zweite Zahl im Vollbild („> 30 ct“) + Quelle
6. Vorher/Nachher-Wischer mit Mint-Linie (24 → 46 Module)
7. Liste „ALSO:“ + 3 nummerierte Pillen, jede exakt auf das gesprochene Wort
8. Ausblick: „MORGEN · … · 2/16“, großes Wort, Neugier-Zeile
9. Schluss-Satz-Pille
10. **Stempel 3,0 s mit Logo + gesprochenem Schluss:** t0 = Ende Stimme + 0,35 s. Schleier zieht hoch, `claim3.mp3` startet bei t0+0,15. **Logo (kombi-gestapelt, negativ, `logo.svg`) poppt bei t0+0,4 ein = auf „Wattkumpel“.** Pille fällt ab t0+1,28 aus scale 2,6 / −12° auf 1 / −4° und **prallt bei t0+1,56 auf = auf „Ehrlich“**; dort Stauchen, Ring-Druckwelle (Ring erst ab Aufprall sichtbar), Bild wackelt 6× um 12 px, Stempel-Geräusch. Loop bei t0+3,0, Reel-Ende t0+3,35.
11. **Loop:** zurück auf den Zustand von Bild 0, sodass das letzte Bild Bild 0 entspricht.

---

## 8. Ton: Sound-Logo, Effekte, Musik

- **Sound-Logo:** bei 0,0 s, −14 dB. Neues Logo (1,8–2,4 s, deutlich hörbar) wird gerade ausgewählt, Kandidaten in `soundlogo/`. Bis dahin `sfx/logo.wav`.
- **Feste Effekt-Bibliothek** `sfx/` (nie neu erzeugen), feste Pegel (Jannik 18.12., 14:35: 6 dB leiser als vorher): `slam` −24 · `wisch` −28 · `pop` −26 · `tick` (Zähler) −28 · `stempel` −14 dB; Sound-Logo unverändert. Max. 1 Effekt pro 0,3 s, die Stimme bleibt vorne.
- **Effekte vorerst AUS (Jannik 18.12., 14:38):** Nur Stimme + Claim + Musik. Kein Sound-Logo, keine Swooshes/Pops/Ticks/Stempel, bis Jannik sie wieder freigibt.
- **Musikquelle (Jannik 20.12.): Suno** (bezahltes Abo für kommerzielle Nutzung). Die ElevenLabs-Tracks in `musik/` waren nur Tests. Ein Sound-Logo gibt es noch nicht, also bleibt es weg.
- **Musik (Jannik 18.12.): muss auf dem HANDY gut hörbar sein.** KI-Musik hat oft ~90 % ihrer Energie unter 150 Hz, das gibt ein Handylautsprecher nicht wieder. Darum: Musik mit EQ (Hochpass 70 Hz, −4 dB bei 60 Hz, +4 dB bei 2,5 kHz) und **Pegel messen mit Hochpass 300 Hz (Handy-Simulation): Musik 6 LU unter der Stimme**. Sanftes Ducking (Sidechain ratio 2, attack 40 ms, release 500 ms), Ein-/Ausblende 0,3/0,8 s, Gesamt −14 ±1 LUFS. Prüfen: In einer Sprechpause muss die Musik (Handy-Simulation) höchstens ~10 dB unter dem Sprachpegel liegen. Werkzeug: `reel01-neu/music_mix.py <musik.mp3> <out.wav>`. Quelle/Lizenz: `musik/musik.json` (ElevenLabs Music, Starter-Abo). Stil: modern, dunkel, kein 0815-Jingle.
- Mix siehe `mix.py`: adelay + volume je Effekt, amix, danach auf **−14 LUFS ±1, True Peak ≤ −1,5 dBTP** bringen (Gain + `alimiter` mit `level=0`, dann messen).
- **Musik:** nur rechtefrei mit Gewerberecht (z. B. eigener Suno-Track mit Bezahl-Abo). Chart-Songs aus den Apps sind verboten. Pegel −9 dB mit Ducking unter der Stimme. *Quelle noch offen, das entscheidet Jannik.*

---

## 9. Higgsfield-Budget

- **Max. 25 Credits pro Reel**, Fotos + Clips zusammen.
- Bild: `seedream_5_5` 9:16 = 1,5 Credits. Clip: `happy_wan` 5 s, 720p, 9:16, `generate_audio:false` = 10 Credits.
- Typisch: 1 KI-Plan + 1–2 Fotos + 1–2 Clips. Clips und Fotos aus früheren Reels wiederverwenden, wo sie passen.
- Clips als Einzelbilder (`ffmpeg -i clip.mp4 clip/%04d.jpg`) einbinden und per `__seek` frame-genau tauschen.

---

## 10. Render-Pipeline

Voraussetzungen: Node 18+, `puppeteer-core`, Google Chrome, ffmpeg, Python 3.

```
cd reels/reelNN-thema
python3 build.py                                   # index.html erzeugen
node render.js "$PWD/index.html" "$PWD/out" stills 0,3,8,15,22,28,31.5   # Standbilder prüfen
node render.js "$PWD/index.html" "$PWD/out" full <DAUER_S>               # alle Frames
python3 mix.py                                     # mix.wav (Zeiten oben in mix.py anpassen)
ffmpeg -framerate 30 -i out/frames/%05d.jpg -i mix.wav -c:v libx264 -crf 18 -pix_fmt yuv420p -c:a aac -b:a 192k -shortest ../wattkumpel-reelNN-thema.mp4
ffmpeg -i ../wattkumpel-reelNN-thema.mp4 -af loudnorm=print_format=summary -f null -   # Lautheit messen
```

`render.js` braucht den Chrome-Pfad (`/usr/bin/google-chrome`, auf dem Mac `/Applications/Google Chrome.app/Contents/MacOS/Google Chrome`). Pfade in `build.py` sind relativ.

---

## 11. Abnahme-Checkliste (vor jeder Abgabe)

- [ ] 1080×1920, 30 fps, Dauer 28–42 s, Tonspur vorhanden (ffprobe)
- [ ] Bild 0 zeigt den Hook mit Text, letztes Bild entspricht Bild 0 (Loop)
- [ ] Jede Zahl stimmt mit der Quelle überein, und die Quelle steht im Bild
- [ ] KI-Plan geprüft (Norden, Dachachse, keine Schrift, keine Fehler), Module liegen auf dem Dach und nicht auf Kaminen
- [ ] Kein Text abgeschnitten, nichts außerhalb der Sicherheitszone, keine Überlappungen
- [ ] Mindestens 3 Einflug-Typen, keine Fades, Hintergrund bewegt sich durchgehend
- [ ] Stimme ohne Füllwörter, Text synchron zu den Wort-Zeitmarken
- [ ] Badge, Ausblick und Schluss-Satz stimmen mit dem Serienplan überein
- [ ] Stempel 3,0 s, gesprochen „Dein Wattkumpel. Ehrlich gerechnet.“ (claim3.mp3), Logo auf „Wattkumpel“, Aufprall auf „Ehrlich“, Sound-Logo bei 0 s
- [ ] Skript klingt nicht nach Werbung: Nachteil genannt, keine Beteuerungen, kein Druck, „lohnt sich nicht“-Fall erwähnt, wo zutreffend
- [ ] −14 LUFS ±1, True Peak ≤ −1,5 dBTP
- [ ] Higgsfield-Credits ≤ 25 für dieses Reel (notieren)
- [ ] KI-Hinweis im Bild; beim Posten den KI-Schalter in der App setzen
- [ ] 4 Standbilder angesehen (Anfang, Mitte, Stempel, Ende)

---

## 12. Übergabe an ein externes Tool

Der Projektordner liegt in Claude und ist **von außen nicht direkt erreichbar**. Wege, ihn einem anderen Tool zu geben:

1. **Privates GitHub-Repo (empfohlen):** Claude legt das Repo an und pusht `reels/` hinein. ChatGPT/Codex bekommt Zugriff über die GitHub-Verbindung, und Änderungen sind versioniert.
2. **Google Drive:** Ordner als ZIP in Drive ablegen. Das andere Tool liest ihn über die Drive-Verbindung. Nachteil: kein Abgleich zurück.
3. **Manuell:** Dateien aus der Projekt-Bibliothek herunterladen und dort hochladen.

Für das andere Tool gilt: diese Datei zuerst lesen, dann den Serienplan, dann `reel01-neu/` als Vorlage kopieren.
