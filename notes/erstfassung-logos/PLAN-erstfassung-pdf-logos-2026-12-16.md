# Plan: PDF-Erstfassung an Logos bis Donnerstag, 17.12.2026, abends

Stand 16.12.2026, 13:00. Grundlage: `main` @ `9c4188d` (10.12.), Statusnotizen bis 11.12., Druckwortzählung mit `scripts/zaehle_druck.py` (heute neu gezählt).

## Ausgangslage

Das Buch hat heute rund 49.550 Druckwörter und ergab beim letzten PDF-Bau (10.12.) 282 Seiten. Der Vertrag nennt rund 250 Seiten, 17 × 24 cm. Das Wortziel vom 03.11. (rund 54.000) ist damit unterschritten; die Lücke liegt allein bei den Seiten. Bei 176 Wörtern je Seite kostet jede gesparte Seite etwa 176 Wörter.

| Teil | Druckwörter |
|---|---:|
| Vorwort | 866 |
| Kap. 1 Einleitung | 2.873 |
| Kap. 2 Grundlagen | 6.211 |
| Kap. 3 Automation | 2.354 |
| Kap. 4 Lernmechanismen | 4.327 |
| Kap. 5 4D-Phasen | 6.348 |
| Kap. 6 Rollen | 6.926 |
| Kap. 7 Artefakte | 6.575 |
| Kap. 8 Bauanleitungen | 1.374 |
| Kap. 9 Ausblick | 267 |
| Anhang A Prompt-Sammlung | 5.216 |
| Anhang B Lösungshinweise | 2.801 |
| Glossar | 3.137 |
| Transparenzhinweis | 277 |
| **Summe** | **49.552** |

Seitenrechnung (Python, 282 S. Ausgang): Ziel 255 S. heißt −27 S.; davon bringt der Satzhebel „Kapitel beginnen auch links“ (`open=right` → `open=any`) etwa 12 S., der Rest sind rund 2.600 Wörter (5 %). Ziel 250 S. braucht nach dem Satzhebel rund 3.500 Wörter (7 %).

Zu bedenken: Buchholtz kündigte am 09.01. an, die Schrift solle in der Endfassung größer werden. Das kostet Seiten und spricht dafür, die Seitenzahl mit ihm zu klären, statt jetzt auf 250 zu pressen.

## Offene Punkte aus den Notizen, die die Erstfassung berühren

1. **Messy Jobs in Kap. 3** (entschieden 23.11., Entwurf fertig in `claude/messy-jobs-k3/`, nie eingebaut).
2. **Prompting Science Report 5 und Queen & Zou** (Auswertung 06.12., Einbau offen) sowie **Working with AI / SciNet** (Vorschlag 24.11., Entscheidung offen).
3. **Platzhalter:** Impressum `[Monat] 2026`, ISBN, DOI, Fondslogo (`include/preamble.tex`, Z. 198); Transparenzhinweis Z. 9 „[Optional: …]“.
4. **Satz:** 6 Bildfußnoten auf der Folgeseite (`pruefe-bildfussnoten.py`); Kap. 9 Ausblick hat nur 267 Wörter.
5. **Buchtitel** (Vorschläge 10.12., Entscheidung offen) und **Cover** (Stand 11.12.).
6. **Förderbedingung TH Köln:** Erscheinen „noch im Antragsjahr 2026“. Das ist nicht mehr zu halten; Frau Schlüter fragen, ob die Zusage für 2027 fortgilt. Nicht Teil der PDF-Arbeit, aber diese Woche fällig.

## Zeitplan (fünf kurze Sitzungen)

| Wann | Sitzung | Inhalt | Ergebnis |
|---|---|---|---|
| Mi 13–15 Uhr | S1 Kürzen Teil II | Kap. 5, 6, 7 und Anhang A: Kürzungsliste je Abschnitt nach den drei Ringen, Roman wählt per MC, Einbau auf Branch `erstfassung` | Diff, Druckwörter neu |
| Mi 15–17 Uhr | S2 Kürzen Teil I + Kap. 3 | Kap. 2 und 4 nach Ringen; je nach Entscheidung Messy Jobs in Kap. 3 einbauen; Satzhebel `open=any` | Diff, Druckwörter neu |
| Mi abends (läuft allein) | S3 Quellenprüfung | Jeder `@schlüssel` hat einen Eintrag in `references.json`; ungenutzte Einträge; DOIs auf Form prüfen, Stichprobe auflösen; Adesope et al. (2017) am Original | Befundliste |
| Do 9–12 Uhr | S4 Qualitätsprüfung Text | Stil- und Phrasenprüfung (Skill `stil-review`) nur über die geänderten Abschnitte; Lernfragen gegen Lösungshinweise; Glossar gegen Schlüsselbegriffe-Kästen; Anonymisierung; Querverweise | Korrektur-Diff |
| Do 13–17 Uhr | S5 PDF-Bau und Versand | Platzhalter füllen („Erstfassung zur Prüfung, Dezember 2026“), Wasserzeichen „Entwurf“ erwägen, `quarto render --profile print --to pdf`, alle Seiten als Bild sichten, Merge nach `main`, PDF nach Tresorit, Mail an Buchholtz als Entwurf | PDF + Mailentwurf |

Puffer: Do 17–20 Uhr.

## Begleitmail an Buchholtz (Inhalt, Entwurf in S5)

Erstfassung zur Prüfung; Bitte um die Änderungsliste nach Eigenformatierung; offene Fragen aus `logos-vertrag-und-formatvorgaben.md`: Satzspiegel und Schriftgrad bei 17 × 24, PDF/X und Beschnitt, Mindestauflösung und Farbraum, Lage der 20 Farbseiten, KI-Nachweis im Impressum, Seitenzahl (rund 255 statt 250), Titel/Untertitel, Erscheinungstermin.

## Startaufträge

Jede Sitzung: Repo `TH-Koln-Bartnik/genai4teaching` frisch klonen (Push-Zugriff), Branch `erstfassung` (S1 legt ihn an, die anderen ziehen ihn), diese Datei lesen, Fragen nur als Multiple Choice, am Ende Status nach `claude/erstfassung-logos/` und `notes/erstfassung-logos/`.
