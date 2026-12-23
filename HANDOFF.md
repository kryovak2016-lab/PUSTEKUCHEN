# HANDOFF - PUSTEKUCHEN
Stand 23.12.2026, Branch `test/first-sound`: Klangkern steht, Hörrunde 3 ist raus. Noch kein Plugin, keine GUI.
- Holzbläser, komplett berechnet. Wunsch: Klang wie SAUNA, aber facettenreicher; Querflöte, Oboe, tiefe Bassflöten; keine Piccolo; perfekt gestimmt; echter Windcharakter. Nicht höhenlastig.
- `dsp/wind.h` ein Rohr (JET = Flöte, REED = Doppelrohrblatt auf Konus), `tones.h` 6 Instrumente (Flute, Alto, Bass, Contrabass, Oboe, Cor anglais), `engine.h` Spieler (Atem, Zunge, Klappen, Legato, Vibrato), `room.h` Hall aus SAUNA, `tuning.inc` Längentabelle je Taste und Blasdruck (von `tools/calibrate.cpp`).
- **Nach jeder Änderung an wind.h/tones.h calibrate neu laufen lassen** (aus dem Repo-Ordner), sonst stimmt nichts.
- **Zwei Engines.** `engine.h`/`wind.h` = Rohr (Flötenchor: abgenommen, wird SIGNATURE, Klang nicht ändern). `alive.h` = Solo-Spieler ab Runde 2: jeder Oberton ein Oszillator mit eigener Bewegung, Pegel aus `measured.inc` (VSCO 2 CE, CC0, nur Messwerte), tiefe Flöten gemischt mit `tube.inc` (Farbe des Rohrs).
- Feedback Runde 1: Chor und Kraft unten super; Soli zu synthetisch, Querflöte kaum erkennbar, Übergänge unnatürlich, Originale 50 % besser. Tiefere Oboe gewünscht -> Englischhorn, Heckelphon, Fagott.
- Lehre: stehende Spektren vergleichen reicht nicht. `tools/tracks.py` misst je Oberton Eigenbewegung (echt 1,5-5 dB, Rohr nur 0,5), Farbe gegen Lautstärke, Ansatz, Luft.
- Feedback Runde 2: Chor (2) = SIGNATURE, sehr gut, nicht mehr anfassen; Fagott (5c) gut; Ensemble (6) herrlich, so lassen; Bassflöte gut, Luft war zu gleichmäßig; Querflöte tiefer gewünscht; Gleiten wie Osmose, aber geblasen.
- Runde 3 in `alive.h`: Luft nach Lage (`height`), Böen, Luft vor dem Ton, drei Ansätze, Atemvorrat (`lungs`), Einatmen (`inhale`), Kontraaltflöte (der "Bariton"), **SLIDE** (`slidePath`, `veil`; `lean()` = Tastendruck/MPE bestimmt den Gleitweg). Beide Demos (2 und 6) wurden mit dem Stand davor gerendert.
- Quelle Blastechnik: Fletcher 1975 (JASA), Blasdruck steigt mit der Tonhöhe, Lippen unten weit offen, Vibrato bewegt vor allem Obertöne.
- Messfalle: Phasenmessung mit großem Abstand ist um Vielfache von 20 Hz mehrdeutig. Immer mit `tools/cents.py` (FFT-Spitze) gegenprüfen.
- Stand der Prüfung: Median < 0,5 Cent, schlechteste Taste 4 Cent; 240 Legato-Sprünge ohne Umkippen. Tabelle gilt für 48 kHz (Rohr rechnet mit 96 kHz); andere Raten noch prüfen.
- Messvorlage: VSCO 2 CE (CC0), nur gemessen, nichts davon im Plugin.
- Die tools/*.py haben noch feste Pfade aus dem ersten Chat.
- Nächste Schritte: Hörfeedback, dann Plugin-Gerüst aus SAUNA/NACHTEULE (Workflows zuerst auf main), GUI. Schwester HEILIGS BLECHLE übernimmt Spieler, Raum und Stimmtabelle.
