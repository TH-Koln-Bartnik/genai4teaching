# Status: Kurztitel nach Nature-Muster, Online-Elemente als Abbildung (10.12.2026)

Auftrag Roman (10.12.): Titel von Abbildungen und Tabellen sind zu lang; Kurzform wie bei Nature (Beispiel: Singhal et al. 2025, „Fig. 1 | Med-PaLM 2 performance on MultiMedQA“), auch für Tabellen; Verzeichnisse aktualisieren. Nachtrag: Artefakte und Beispiele wie der Film in Kap. 1 bekommen online ebenfalls eine Überschrift als Abbildung.

## Umgesetzt (Branch `kurztitel-nature` von `main` @ ccfd7de)
- `kurztitel-fussnoten` (14.11., nie gemergt) eingebracht. Konflikte in Unterschriften zugunsten `main` gelöst (anonymisierte Texte), danach per Skript umgebaut; Praxisbeispiele-Satz zur fünften Lernpfad-Linie auf die Tabelle umgestellt.
- `notes/kurztitel-nature/apply.py`: 74 Titel auf 2–6 Wörter gekürzt (Nominalphrase, Medienpräfix „Film:“, „Lernspiel:“, „Animation:“, „Widget:“, „Lernsong:“, „Teaser:“, „Hörstück:“ wo das Objekt ein Medium ist; „(online)“ bei reinen QR-Verweisen). Detail, Quelle, Legende stehen in der Fußnote. Noch lange Unterschriften aus `main` (Buchübersicht, Tutor-Bot, Linien-Widget, Kap. 8 Druck-Divs, Modellübersicht) in Titel + Fußnote umgebaut.
- 27 Online-Elemente (Filme, Animationen, Lernspiele, Widgets, OJS-Rechner Little's Law und Bullwhip, Detektor-Duell, Hörstück) als nummerierte Abbildung gefasst, Titel über dem Rahmen (`fig-cap-location="top"`), gleiche ID wie das Druck-Gegenstück; kursive Beschreibungszeilen darunter wurden Fußnoten (`[^abb-…-online]`). Neu nur online: `fig-spiel-hoeher-tiefer`, `fig-video-acemoglu`, `fig-podcast-forschende-ki`. Galerie im Vorwort bewusst ohne Nummer (Navigation, kein Inhalt).
- Generator `scripts/detektor-einbetten.py` nachgezogen.
- Lernpfade-Tabelle (Vorwort) an die heutige Gliederung angepasst: Abschnitt 4.3 statt 4.5, Kapitel 1 bis 8, Bauanleitungen in Kapitel 8 statt Praxis-Primer in Anhang C.
- `kapitel08-bauanleitungen.qmd`: Links `anhang-primer.html#` → `kapitel08-bauanleitungen.html#`.

## Prüfung
- HTML (Quarto 1.8.25): Exit 0, nur bekannte OJS-Warnungen; Sichtprüfung Kap. 1 (Film mit „Abbildung 1.1: Film: Aufstieg und Ende der Prompt-Tricks“ über dem Rahmen) und Kap. 7 (Bullwhip-Rechner läuft in der Abbildung).
- PDF (`--profile print`): Exit 0, 282 Seiten, keine `??`; Abbildungs- und Tabellenverzeichnis nur Kurztitel. `pruefe-bildfussnoten.py`: 6 Fußnoten auf Folgeseite (vorher 9), bleibt für den Endsatz.
- Achtung Umgebung: PDF-Lauf leert `docs/`; danach HTML neu rendern und `docs/downloads-*` per `git checkout` zurückholen. Cloud: `apt-get update` vor `texlive-fonts-extra texlive-lang-german`.
- Download-PDF/EPUB in `docs/` **nicht** ersetzt (Konvention: nur nach Rückfrage). EPUB nicht gerendert.

## Entscheidungen Roman (MC, 10.12.)
- Merge nach `main`: ja, erledigt (`main` @ 7b593e3, fast-forward), online über GitHub Pages.
- Medienpräfix („Film:“, „Lernspiel:“, „Widget:“ …) bleibt im Titel.
- Download-PDF/EPUB noch nicht ersetzen, erst beim Endsatz für Logos.

## Offen
- Endsatz: 6 Fußnoten auf Folgeseite (`pruefe-bildfussnoten.py`).
- Branches `kurztitel-fussnoten` und `kurztitel-nature` sind gemergt und können gelöscht werden.

Ablage geprüft: Projekt ✓ / Repo ✓ (gepusht, gemergt: ja) / Tresorit ✗ (in dieser Sitzung kein Ordner verbunden)

## Titelliste
| ID | Titel 14.11. | Neu (Druck) | Online |
|---|---|---|---|
| `tbl-lernpfade` | – (lange Unterschrift) | Lernpfade durch das Buch |  |
| `tbl-mechanismen` | Didaktische Mechanismen des Buchs nach Lernziel | Didaktische Mechanismen des Buchs |  |
| `fig-video-stuetzraeder` | Film über Prompt-Tricks, die mit besseren Modellen entfallen (Standbilder) | Film: Aufstieg und Ende der Prompt-Tricks |  |
| `fig-llm-nutzung-bloom` | Gespräche von Studierenden mit Claude nach Stufen der Bloomschen Taxonomie | Studierendengespräche mit Claude nach Bloom-Stufe |  |
| `tbl-buchuebersicht` | Aufbau des Buchs | Aufbau des Buchs |  |
| `fig-qr-grundbegriffe` | Lernspiel zur Prüfung zentraler Begriffe | Lernspiel: Grundbegriffe (online) | Lernspiel: Grundbegriffe |
| `fig-harness-schichten` | Sprachmodelle mit wachsender Umgebung: Werkzeuge, Gedächtnis, Arbeitsschleife | Wachsende Umgebung um das Sprachmodell |  |
| `tbl-modell-harness-agent` | Modell, Harness und Agent im Vergleich | Modell, Harness und Agent |  |
| `fig-modellklassen` | Vier Klassen von Sprachmodellen nach Leistung und Datenkontrolle | Modellklassen nach Leistung und Datenkontrolle |  |
| `fig-abo-stufen` | Abo-Stufen der großen Anbieter: Modell, Denkstufe und Kontingent je Preis | Abo-Stufen der großen Anbieter |  |
| `fig-modellwahl-baum` | Entscheidungsbaum zur Wahl von Modellklasse und Preisstufe | Entscheidungsbaum zur Modellwahl |  |
| `tbl-modellstand` | Modelle und Preisstufen der Anbieter im November 2026 | Modelle und Preisstufen, November 2026 |  |
| `tbl-einschraenkungen` | Sechs gezielte Einschränkungen in didaktischen Prompts | Einschränkungen in didaktischen Prompts |  |
| `fig-qr-llm-rag-agent` | Lernspiel zur Unterscheidung von LLM, RAG und Agent | Lernspiel: LLM, RAG oder Agent? (online) | Lernspiel: LLM, RAG oder Agent? |
| `fig-chatbot-zu-agent` | Vom Chatbot zum Agenten: Spielraum des Modells über den Ablauf | Vom Chatbot zum Agenten |  |
| `fig-skills-handbuch` | Skills: stufenweises Laden von Anleitung und Zusatzdateien | Stufenweises Laden von Skills |  |
| `tbl-bausteine` | Fünf Bausteine einer dauerhaften Arbeitsumgebung | Bausteine einer dauerhaften Arbeitsumgebung |  |
| `fig-agenten-gedaechtnis` | Vier Stufen des Agentengedächtnisses, vom Spickzettel zum Archiv | Vier Stufen des Agentengedächtnisses |  |
| `fig-video-token-genres` | Film über die Vorhersage des nächsten Tokens in neun Genres (Standbilder) | Film: Das nächste Token in neun Genres |  |
| `fig-onet-tasks` | 25 Aufgaben von BWL-Lehrenden: Häufigkeit und Gespräche mit Claude | Aufgaben von Lehrenden und Claude-Nutzung |  |
| `tbl-acemoglu` | Lehraufgaben, die KI übernimmt, unterstützt oder neu schafft | Lehraufgaben: automatisiert, unterstützt, neu |  |
| `fig-ki-arbeitsweisen` | Fünf Arbeitsweisen mit KI und die Verteilung der Arbeitsschritte | Fünf Arbeitsweisen mit KI |  |
| `fig-ki-durchspiel` | Eine Lehraufgabe in fünf Arbeitsweisen mit KI, als Dialog durchgespielt | Eine Lehraufgabe in fünf Arbeitsweisen |  |
| `fig-spacing` | Illustration: zeitlich verteiltes Lernen (spacing) | Zeitlich verteiltes Lernen (Spacing) |  |
| `fig-interleaving` | Illustration: inhaltlich gemischtes Lernen (interleaving) | Gemischtes Lernen (Interleaving) |  |
| `fig-testing-effect` | Illustration: testgestütztes Lernen (test-enhanced learning) | Testgestütztes Lernen (Testing-Effekt) |  |
| `tbl-semester-simulator` | Annahmen des Semester-Simulators | Annahmen des Semester-Simulators |  |
| `fig-semester-simulator` | Semester-Simulator: Lernende und Abkürzende in Woche 8 | Semester-Simulator |  |
| `tbl-stand-kap3` | Kernaussagen und Belege zu Kapitel 4 | Kernaussagen und Belege, Kapitel 4 |  |
| `tbl-4d` | Vier Kompetenzen des AI-Fluency-Modells | Kompetenzen des AI-Fluency-Modells |  |
| `fig-4d-kreislauf` | Der 4D-Kreislauf mit äußerer und innerer Schleife | Der 4D-Kreislauf |  |
| `fig-qr-kompetenzrahmen` | Vergleich von fünf KI-Kompetenzrahmen (online) | Kompetenzrahmen im Vergleich (online) |  |
| `tbl-kompetenzrahmen` | Fünf KI-Kompetenzrahmen im Vergleich | Fünf KI-Kompetenzrahmen |  |
| `fig-performance` | Zeithorizont von KI-Agenten 2019–2026 | Zeithorizont von KI-Agenten |  |
| `fig-scaling-laws` | Zwei Skalierungsgesetze: Rechenaufwand im Training und Denkzeit | Zwei Skalierungsgesetze |  |
| `fig-ki-kosten` | Kosten je Expertenfrage (GPQA), 2025–2026 | Kosten je Expertenfrage |  |
| `fig-tutor-kosten` | Semesterkosten eines Tutor-Bots, 2025–2026 | Semesterkosten eines Tutor-Bots |  |
| `tbl-doc-phases` | Dokumentation der KI-Nutzung nach Arbeitsphasen (Beispiel) | Dokumentation nach Arbeitsphasen |  |
| `tbl-llm-scale` | Grade der KI-Nutzung | Grade der KI-Nutzung |  |
| `tbl-doc-tools` | Dokumentation der KI-Nutzung nach Werkzeugen (Beispiel) | Dokumentation nach Werkzeugen |  |
| `tbl-doc-reflection` | Reflexionstagebuch zur KI-Nutzung (Beispiel) | Reflexionstagebuch zur KI-Nutzung |  |
| `fig-interaction-types` | Vier Arten der Interaktion von Studierenden mit Sprachmodellen | Interaktionsarten von Studierenden mit KI |  |
| `fig-gmeiner-pillars` | Vier Säulen KI-resistenter Aufgabenstellungen | Vier Säulen KI-resistenter Aufgaben |  |
| `tbl-vier-saeulen` | Prüfungsformate nach den vier Säulen | Prüfungsformate nach den vier Säulen |  |
| `tbl-kurs-phasen` | Drei Phasen der KI-Integration in einen Kurs | Phasen der KI-Integration in einen Kurs |  |
| `fig-tutor-bot-bwl` | Tutor-Bot für BWL-Grundlagen (Screenshot) | Tutor-Bot für BWL-Grundlagen |  |
| `tbl-suchtypen` | Vier Typen von KI-Suchhelfern | Typen von KI-Suchhelfern |  |
| `tbl-werkzeugtyp-phase` | Werkzeugtypen je Phase der Literaturrecherche | Werkzeugtypen je Recherchephase |  |
| `tbl-paper-analysis-types` | Arten der Paper-Analyse mit KI | Arten der Paper-Analyse mit KI |  |
| `tbl-schreibtrainer` | Acht Schreibtrainer entlang der Abschlussarbeit | Schreibtrainer entlang der Abschlussarbeit |  |
| `fig-qr-schreibtrainer` | Schreibtrainer zum Kopieren (online) | Schreibtrainer zum Kopieren (online) |  |
| `fig-video-making-of` | Making-of eines Erklärvideos mit Claude Code | Film: Making-of eines Erklärvideos |  |
| `fig-video-ps2pal-ablauf` | Ablauf des Physik-Tutors PS2 Pal | Film: Ablauf des Physik-Tutors PS2 Pal |  |
| `tbl-bsp-uebersicht` | Beispiele des Kapitels im Überblick | Beispiele des Kapitels |  |
| `fig-druck-lernsong-forecast` | Lernsong zu Prognosefehlern (MAD, MAPE), Standbild | Lernsong: Prognosefehler |  |
| `fig-druck-widget-linie` | Linien-Widget zu Kapazität und Engpass | Widget: Engpass in der Linie |  |
| `fig-littles-law` | Little's Law in drei Szenarien | Little's Law in drei Szenarien |  |
| `tbl-papier-im-raum` | Papierarbeit und Auswertung: vier Ideen des Bok Center | Papierarbeit im Raum (Bok Center) |  |
| `fig-druck-fallstudie-kaya` | Teaser zur Fallstudie Backhaus Kaya (Standbild) | Teaser: Fallstudie Backhaus Kaya |  |
| `fig-bullwhip` | Bullwhip-Effekt in drei Szenarien | Bullwhip-Effekt in drei Szenarien |  |
| `tbl-prompts-online` | Online verfügbare Prompts und Aufgabenstellungen | Prompts in der Online-Fassung |  |
| `fig-qr-prompt-sammlung` | Vollständige Prompt-Sammlung (online) | Prompt-Sammlung (online) |  |
| `tbl-primer-weiche` | Vier Formate und ihre Lehrziele | Vier Formate, vier Lehrziele |  |
| `fig-primer-eoq` | Animation zur optimalen Bestellmenge | Animation: Optimale Bestellmenge |  |
| `fig-primer-folien` | Dieselbe Folie ohne und mit Regelwerk | Folie ohne und mit Regelwerk |  |
| `tbl-primer-lernsongs` | Vom Lehrziel zum Songtyp | Vom Lehrziel zum Songtyp |  |
| `fig-primer-lernsongs` | Vollfassung von Primer C: Lernsongs (online) | Bauanleitung Lernsongs (online) |  |
| `tbl-primer-lernspiele` | Vom Lehrziel zum Spieltyp | Vom Lehrziel zum Spieltyp |  |
| `fig-primer-lernspiele` | Vollfassung von Primer D: Lernspiele (online) | Bauanleitung Lernspiele (online) |  |
| `tbl-modelluebersicht-online` | – (lange Unterschrift) | Modelle und Preisstufen (lebende Fassung) |  |
| `fig-detektor-duell` | Urteile eines Lehr-Detektors über Texte von Menschen und KI | Urteile eines Lehr-Detektors | Selbsttest: Detektor-Duell |
| `fig-spiel-hoeher-tiefer` | – (lange Unterschrift) | Lernspiel: Höher oder tiefer |  |
| `fig-video-acemoglu` | – (lange Unterschrift) | Film: Aufgabenmodell an Lehraufgaben |  |
| `fig-podcast-forschende-ki` | – (lange Unterschrift) | Hörstück: Forschende über KI |  |
