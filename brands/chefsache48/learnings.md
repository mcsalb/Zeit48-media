# Learnings chefsache48

Jeden Sonntag: Metricool-Zahlen der Vorwoche eintragen (Reichweite, Saves, Shares, Kommentare, bei LinkedIn Impressionen/Klicks) und ableiten, welche Hooks und Formate funktionieren.

## Wochen

### KW47 (Auswertung 22.11.2026, Daten Metricool 15.–22.11.)
- Account frisch gestartet, Zahlen noch sehr klein → nur Tendenzen.
- Top: Reel Stundensatz (Mi) – Reichweite 18, 25 Views. Flop-Signal: Ø Zuschauzeit 2,7 s, Skip-Rate 88,9 % in den ersten 3 s.
- Bild Resturlaub: Reichweite 4, 3 Likes. Karussell E-Rechnung: Reichweite 3, 11 Views, 1 Like. Keine Saves, Shares, Kommentare.
- Folgerung: Hook muss ab Frame 0 stehen (bisher blendete er ein → erstes Bild fast leer). Ab KW48 in reel.html geändert: Label + Hook der ersten Szene sofort sichtbar (abschaltbar mit "einblenden": true). Reels bleiben das Reichweitenformat; Karussells brauchen mehr Zeit/Follower.
- Technik: {"cta":true} schnitt die Wortmarke rechts ab (120 px) → brand.js ende() jetzt 104 px. Hooks über ~11 Zeichen pro Zeile bei hg ≥ 110 laufen in den rechten Rand – hg 100–112 nehmen.
- Musik: Metricool-Audio-Katalog liefert „Authorization Error“ (vermutl. Instagram nicht mit Facebook-Seite verknüpft) → Reels ohne Musik angelegt.
- Beste Zeiten laut Metricool: Mo–Sa 10 Uhr, So 10 bzw. 18 Uhr.

### KW48 (Auswertung 29.11.2026, Daten Metricool 22.–29.11.)
- Top: Reel Skonto (Mo) – Reichweite 35, 38 Views, 1 Like; aber Ø Zuschauzeit 2,0 s, Skip-Rate 88,9 %.
- Reel „1 Stunde versickert“ (Do): nur Reichweite 5, aber Ø Zuschauzeit 5,3 s, Skip-Rate 80 % → Rechen-Hook hält etwas besser.
- Feed-Posts: Reichweite 2–4 je Post, je 0–1 Like, 7 Views beim Jahreswechsel-Karussell. Keine Saves, Shares, Kommentare, keine neuen Follower aus Posts.
- Folgerung: Hook-Problem bleibt (Skip > 80 %). Ab KW49 Timo-Story-Reels: Gesicht + Hook-Satz + Karte ab Frame 0, Stimme. Nächste Woche prüfen, ob Skip-Rate und Zuschauzeit besser werden. Karussells/Bilder weiter als Speicher-Content, Reichweite kommt über Reels.
- Beste Zeiten laut Metricool weiter 10 Uhr an allen Tagen (zweitbester Slot So 18 Uhr).
- KW49 Technik: Timo-Reels mit espeak-Platzhalterstimme. Stempel (stamp) mit Zahl + € braucht &nbsp;, sonst Umbruch und Überlappung mit Timos Kopf; Label kurz halten (sonst stößt es an „SCHRITT n/N“).
- KW49 Musik: Audio-Katalog weiter „Authorization Error“ → beide Reels ohne Musik (nur Sprachspur). Metricool-IDs KW49: 446354542, 446354552, 446354558, 446354567, 446354578, 446354594, 446354607 (Story).

### KW49 (Auswertung 06.12.2026, Daten Metricool 29.11.–06.12.)
- Keine Post-/Reel-Daten: Die 7 KW49-Entwürfe (446354542 … 446354607) wurden nicht freigegeben und stehen weiter als Entwurf/„Pending“ im Planer → nichts veröffentlicht. Nur die KW48-Story (So 29.11.) lief.
- Follower stabil bei 4, Kontoreichweite 1 (29.11.), sonst 0. Ohne Veröffentlichung kein Test der Timo-Reels möglich.
- Folgerung: Freigabe ist der Engpass, nicht der Inhalt. Timo-Reel-Test (Skip-Rate < 80 %?) auf KW50 verschoben; Ralf im Bericht ausdrücklich auf „freigeben“ hinweisen.
- Beste Zeiten laut Metricool weiter 10 Uhr an allen Tagen (So zweitbester Slot 18 Uhr).
- KW50 Musik: Audio-Katalog funktioniert jetzt (kein Authorization Error mehr). Suche liefert mehrere Treffer → numerische audioId nötig. Mo „Lofi Street“ (bbox), Do „Beautiful (Instrumental)“ (Jonny Houlihan), audioVolume 20.
- KW50 Technik: Stempel rechts neben einer Karte nur, wenn die Karte ≤ 470 px breit ist – sonst ragt er über den Rand oder auf Timos Kopf (r_shrug/r_wow heben den Kopf). Sätze mit > 3 Zeilen Headline vermeiden, Reel sonst > 25 s.
- KW50 Metricool-IDs: 456340616 (Mo), 456340658, 456340677, 456341145 (Do), 456340994, 456341011, 456341025 (Story).
