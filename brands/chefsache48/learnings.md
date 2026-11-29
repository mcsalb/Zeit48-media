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
