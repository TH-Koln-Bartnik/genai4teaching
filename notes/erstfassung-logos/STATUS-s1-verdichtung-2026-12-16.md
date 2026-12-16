# Status S1: Inhaltliche Verdichtung (16.12.2026, nachmittags)

Auftrag Roman (16.12., 13:25): kein Seitenziel, nur inhaltliche Verdichtung (Dopplungen raus, Konzentration auf besonders wichtige Themen); Roman prüft selbst. Neue Inhalte (Messy Jobs, Prompting Report 5/Queen & Zou, Working with AI/SciNet) laufen in einem eigenen Thread; Kap. 3 und der Prompting-Mythen-Abschnitt in Kap. 2 blieben deshalb unberührt.

Branch `erstfassung` (von `main` @ b0423ff), Commit 04efa6e, gepusht, nicht gemergt. Diff: https://github.com/TH-Koln-Bartnik/genai4teaching/compare/main...erstfassung

Vorgehen: Absatz-Ähnlichkeitssuche über alle Kapitel (TF-IDF) plus Suche nach Studien, die in mehreren Kapiteln erzählt werden. Was im Druck wegfällt, bleibt meist online (`.content-visible when-format="html"`), echte Dopplungen sind durch Verweise ersetzt.

## Änderungen
- Kap. 1 „Was hilft?“: Oreopoulos, Gallegos, Maier, Ates nur noch als Aussage mit Quelle; Zahlen stehen in Kap. 4.
- Kap. 4 „Evidenz“: Bastani verweist auf Kap. 1 statt es neu zu erzählen; Oreopoulos (Mastery), Rismanchian, Melanou nur online; Kasten Yuen (sokratischer Dialog) nur online (Prompt steht in Anhang A).
- Kap. 5: Abbildung „Kosten je Expertenfrage“ (GPQA) nur online, Tutor-Kosten bleibt; Kasten Strömberg (Hausaufgaben/Klausur) nur online (Evidenz in Kap. 4); Beispiel Nachhaltigkeitsübung im Druck als Kurzfassung (Original nannte ein reales Unternehmen und Bing Copilot/GPT-4); Description-Brücke auf zwei Sätze.
- Kap. 6: Kasten „Tutor-Angebote der Anbieter“ nur online; Maryland und Rhein-Waal als Verweis auf Kap. 7; 4D-Absätze bei Copilot, Tutor, Simulator ohne Wiederholung der Studien aus dem Abschnitt darüber.
- Kap. 7: Prinzip-Kästen Fragen-Generator und Tutoring verweisen auf Kap. 4 statt die Studien zu wiederholen; Chernikova und Chen & Yang je nur einmal; Beschreibung des Quiz-me-Prompts im Druck in einem Satz (Wortlaut in Anhang A).

## Zahlen (scripts/zaehle_druck.py)
Druckwörter 49.552 → 48.235 (−1.317, etwa 7 Seiten), dazu eine Abbildung weniger. Kap. 1 −70, Kap. 4 −292, Kap. 5 −437, Kap. 6 −255, Kap. 7 −263.

## Geprüft
- `quarto render` (1.8.25) je geänderte Datei nach HTML: läuft, nur die üblichen Querverweis-Warnungen beim Einzelrender. docs/ nicht committet.
- Lernfragen und Lösungshinweise: keine Frage hängt an gestrichenem Drucktext (Maryland bleibt in Kap. 4 und 7).
- Kein PDF-Bau (folgt in S5).

## Nicht angefasst
Kap. 2, 3, 8, Anhang A (12 Prompts, 5.216 Wörter), Vorwort, Glossar.
