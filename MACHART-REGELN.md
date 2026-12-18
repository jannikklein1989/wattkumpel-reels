# Machart-Regeln für Reels (von Jannik, 18.12.2026)

Quelle: Janniks Beschreibung seines Beispiel-Reels (anderes Projekt, Serie „30 Tage, 30 Tipps“, Tag 13 Bilderwand).
NUR die MACHART übernehmen (Aufbau, Timing, Animationen, Übergänge, Sound-Logik, Bild-/Clip-Workflow, Render-Weg).
NICHT übernehmen: Farben, Schriften, Logo, Markenname, Slogan, Stimme, Tonalität, Dialekt des Beispiels. Fehlt ein eigener Wert für eine Rolle → Jannik fragen.
Projektwerte stehen unten unter „Unsere Werte“.

## 1. Grundprinzip
- 9:16, 1080×1920, 30 fps, ca. 28–42 s.
- Ein Tipp pro Reel, mit einer konkreten Zahl.
- Fotos tragen das Reel (KI-Fotos, Vorher/Nachher, 1 kurzer KI-Clip), Code-Grafik erklärt dazwischen.
- HTML-Seite + EINE pausierte GSAP-Timeline, Bild für Bild zu MP4 gerendert.
- Fläche immer gefüllt, Hintergrund bewegt sich immer, KEINE reinen Fades.
- Ende = nahtloser Loop: letztes Bild identisch mit Bild 0.

## 2. Szenenablauf (Zeitraster)
- 0–3 s Hook (Fehler-Urteil, Zahl, Verbot oder Vorher/Nachher; Frage-Hooks selten; Hook-Typ nie zweimal hintereinander). Text steht bei t=0.
- 3–8 s Problem + erste Zahl im Vollbild (Foto/Clip, Kreis-Öffnung).
- 8–22 s Lösung in 2–3 Schritten (Erklär-Karte mit Kicker z. B. „FAUSTREGEL“, Grafik bewegt sich zur Lösung, Textfolge).
- Liste „SO GEHT'S. / in drei schritten.“ + 3 nummerierte Karten, jede exakt auf das gesprochene Wort.
- ca. 20–27 s Beweis Vorher → Nachher (Wischer mit Akzent-Linie, Pillen VORHER/NACHHER).
- (Serie) Ausblick auf die nächste Folge, 2–5 s („Und morgen: …“ + Neugier-Satz, Fortschrittsleiste mit nächster Folge markiert).
- Schluss-Satz als Pille mit Icon + 2,0-s-Stempel.
- 0,8–2,5 s Loop-Szene = Kopie der Startszene → Endbild = Bild 0.

## 3. Text und Timing
- Jede Textszene: Zeile A (Versalien, sehr fett, max. 3 Wörter, 76–87 % Breite, auto-fit auf ~940 px) + Zeile B eng darunter (Kontrastschrift, klein, 1–4 Wörter, endet mit Punkt, gern eingerückt). Dürfen sich berühren.
- Jede wichtige Zahl = eigene Vollbild-Szene (Zahl riesig, Einheit als Zeile B), mind. 1 pro Reel.
- 1 Akzentwort pro Szene in Akzentfarbe.
- Sicherheitszone Text: x 70–1010, y 220–1540.
- Textposition wechselt von Szene zu Szene.
- Zahlen auf dem Bildschirm als Ziffern („5–8 cm“ mit Halbgeviertstrich), im Sprechtext ausgeschrieben.
- Szenenwechsel alle 1,5–3,5 s; lange Szenen (bis ~13 s) nur mit ständiger Bewegung.
- Kein neuer Text, bevor der alte an der Stelle weg ist (Raus 0,5–0,62 s). Ausnahme: Zeile B in Zeile A desselben Blocks.
- Lesezeit nach Einflug: Zeile ≥ 0,8 s; Liste 0,4 s/Punkt, mind. 1,2 s.
- Nie doppelt einblenden (Startzustände explizit setzen).
- Text synchron zu den Wort-Zeitmarken der Stimme.
- Zahl spätestens 0,4 s nach Szenenstart sichtbar; keine Szene startet halbleer.
- Szene fährt raus → Text vorher in 0,2 s weg.

## 4. Animationen (GSAP, eine Timeline)
- inRise: Buchstaben yPercent 110→0, 0,55 s, stagger 0,035, expo.out
- inDrop: Buchstaben yPercent −120→0, 0,6 s, stagger 0,04, back.out(2.2)
- inSlam: Zeile scale 2,3→1, opacity 0→1, 0,42 s, power4.out
- inSqueeze: scaleX 0,08→1 von links, 0,55 s, expo.out
- serIn (Zeile B): Wörter yPercent 105→0, leicht von links, 0,6 s, stagger 0,07, expo.out
- outUp: yPercent −110, 0,32 s, stagger 0,012, power2.in
- outFall: Block fällt mit leichter Drehung raus, 0,6 s, power3.in
- Mind. 3 verschiedene Einflüge pro Reel.
- Kicker: letter-spacing 0,6em → 0,2em beim Einblenden.
- Pillen/Marker: scale 0→1, back.out(2–2.6).
- Zähler zählen hoch (frame-genau, ohne Callbacks).
- Linien zeichnen sich (stroke-dashoffset); gestrichelte Außenkanten laufen ein.
- Grafik-Objekte bewegen sich zur Lösung (expo.inOut, leicht versetzt).
- Kamera atmet: Fotos/Grafiken zoomen immer langsam (1 ↔ 1,03–1,1).
- Bewegter Hintergrund (yoyo über halbe Dauer): 2 weiche Farbflecken wandern diagonal, feines Raster driftet/dreht minimal, Lichtstreifen wischt 3×, leichte Körnung in Stufen, riesige blasse Geister-Zahl wechselt je Szene.
- Wortmarke klein und fest in jeder Szene.

## 5. Übergänge (nie überblenden)
- Kreis: circle(0%)→circle(130%), 0,4–0,5 s, expo.out
- Horizontal aufreißen: inset(50% 0 50% 0)→inset(0), 0,4 s
- Von unten/oben aufziehen: inset(100% 0 0 0)→0, 0,35 s
- Alte Szene nach oben raus (yPercent −100, 0,35 s, power3.in), während die neue öffnet
- Vorher/Nachher-Wischer: clip-path links→rechts + Akzent-Linie, 0,8 s, power2.inOut
- Kamera-Zoom in/aus Grafik (SVG-viewBox, expo.inOut)

## 6. Fester Schluss
- Sprechtext endet mit genau einem festen Schluss-Satz, auf dem Bildschirm als Pille mit Icon.
- Danach 2,0-s-Stempel, in jedem Reel identisch: t0 Schleier (0,25 s) · t0+0,03 geneigte Pille fällt aus scale 2,6/−12° auf 1/−4° (0,22 s, power4.in) · t0+0,25 Aufprall: Stauchen (scaleX 1,06/scaleY 0,94), Ring-Druckwelle, Bild wackelt 6× um 12 px · minimales Atmen · t0+1,8 alles in 0,2 s weg.
- Ton: fester gesprochener Claim-Schnipsel ab t0+0,15 + Stempel-Geräusch ab t0+0,23 (betonte Silbe auf dem Aufprall).

## 7. Ton
- Stimme: kurze Sätze (max. ~12 Wörter), ca. 2,45 Wörter/s (30 s ≈ 55–65 Wörter), vor dem Stempel fertig. Maße als Faustregel („etwa“, „mindestens“), keine Marken. Wort-Zeitmarken nehmen; vor Ausblick und vor Schluss-Satz je 0,5 s Pause.
- Sound-Logo bei 0,0 s unter dem ersten Hook-Wort (kurz, ~0,8 s, −14 dB). Vor 0,3 s kein weiterer Effekt.
- Feste Effekt-Bibliothek (nie neu erzeugen), Pegel fest: slam −16 · wisch −20 · pop −18 · zaehler −20 · Thema-Geräusche −10…−15 · teilen −13 · kamera −18 · stempel −8 dB. Max. 1 Effekt pro 0,3 s, nichts lauter als −8 dB, Stimme vorne. Liste [[zeit_s,"name"],…] im Steckbrief, Build legt sie per adelay+volume an.
- Musik erst beim Finish, nur rechtefrei. −9 dB, Sidechain-Ducking unter der Stimme (threshold 0.04, ratio 3, attack 30, release 500), Fade 0,4/1,2 s, Mix −14 LUFS / TP −1,5.

## 8. KI-Fotos und Clips
- 3–5 Fotos pro Reel: Vorher, Nachher, Hook (optional Detail). Look wie echtes Handyfoto (24 mm, aus der Hand, ~1,4 m), weiches Tageslicht, kein KI-Glanz, kein Text.
- In jedem Foto ein klar sichtbarer Gegenstand in Markenfarbe.
- Ablauf: Vorher erzeugen (Fehler übertrieben, mit Maß) → Nachher = EDIT des Vorher-Bilds („keep everything identical, change ONLY …“) → Hook = Edit mit Person (unscharf, Gesicht nicht erkennbar).
- Im Reel: Foto vollflächig, dunkler Verlauf oben/unten, KI-Kennzeichnung klein. 16 % Markenfarb-Ton einbacken. Keine mix-blend-mode-Ebenen.
- Clips: Standard 1 im Hook, max. 3. Immer Bild-zu-Video aus eigenem Foto. Person nur von hinten. Prompt-Kern: „Camera locked off, handheld feel. Every object keeps its exact shape, size and position. No morphing, no warping, no new objects, no text.“ Clip ≥ Szenendauer, Verlangsamung nie unter 0,75, nie einfrieren. Einzelbilder prüfen.

## 9. Technik
- Pro Reel ein Ordner: reel.json (Steckbrief: id, Dauer, t0, Bilder, Clips, Effekte, Kosten), skript.md, body.html, reel.css, reel.js, Bilder, Clip, voiceover.mp3.
- GSAP: tl = gsap.timeline({paused:true}), alles darauf, window.__timelines[id] = tl. Erst nach Fonts bauen.
- Verboten: Math.random, Date, setTimeout/Interval, requestAnimationFrame, repeat:-1, onUpdate/onComplete, Medien selbst abspielen, externe URLs/Webfonts.
- Startzustände explizit (tl.set vor fromTo, immediateRender:false). Loop: letzte Szene = Kopie der Startszene, Hintergrund yoyo.
- Prüfen: statische Regeln + Bild-für-Bild-Kontrolle (Überschneidungen, doppelte Einblendungen, Lesezeit) + Standbilder bei 0 s, alle ~3 s, Ende.
- Render Cloud: Browser seekt tl auf frame/30, JPEG pro Bild, ffmpeg H.264 30 fps + Mix.

## 10. Selbstcheck vor Abgabe
1. Bild 0 sofort lesbar? 2. Zeile A ≥ 80 % + Zeile B, mind. 1 Zahl im Vollbild? 3. Fläche gefüllt, Hintergrund bewegt, keine Fades, ≥ 3 Einflüge? 4. Kein Text-Überlapp, Lesezeiten, nichts doppelt? 5. Synchron zu Wort-Zeitmarken? 6. Sound-Logo, feste Effekte, Mix −14 LUFS? 7. Vorher→Nachher-Edit, Clip aus eigenem Bild, KI-Kennzeichnung? 8. Fester Schluss-Satz + Stempel, Loop? 9. Timeline sauber? 10. Überall UNSER Design?

## Unsere Werte (wattkumpel) – Stand 18.12.2026, offene Punkte markiert
- Rand: komplett Nachtgrün #062118 (vollflächig bis an den Bildrand), darin weiße Karte mit runden Ecken. Foto-Szenen: Foto mit weißem Rahmen innerhalb der grünen Fläche (Jannik 18.12.).
- Textfarbe: Nachtgrün #062118 auf Weiß, Weiß auf Fotos.
- Akzentfarbe, Schrift A/B, Schluss-Satz, Stempel-Claim, Sound-Logo, Serienformat, Budget-Regel: siehe Thread „Reel-Vermarktung“ bzw. Memory marketing-reels.md.
- Stimme: ElevenLabs Jasin (k3kyDWWXxmwnxRm4FoHH), Ton „ehrlicher Kumpel“, locker per Du.
