# Status: neue Quellen in die Erstfassung eingebaut (16.12.2026)

Branch `neue-quellen-erstfassung` (von `main` @ b0423ff). Nicht gemergt. Kein PDF-Bau in dieser Sitzung (Quarto fehlt im Container); Fence-Bilanz und Zitierschlüssel geprüft.

## Eingebaut

**Kap. 3 Messy Jobs** (Entwurf 23.11., kompakte Variante b):
- 3.1: schwaches/starkes Bündel und drei Prüffragen als Prosa (ohne Tabellenspalte, ohne Kapitelangaben aus dem Buch, da am Buch nicht geprüft); Alchian & Demsetz entfallen.
- 3.2: Autonomieschwelle (Druck), ohne Online-Brücke robots above/below.
- 3.3: Ausnahmeprinzip; O-Ring-Satz mit Kremer (1993).
- Neuer Online-Abschnitt `sec-organisation` (E5 ohne Kasten Demir) mit Druckverweis per URL (kein QR-Bild erzeugt).
- Kürzungen K1–K6 übernommen (angepasst an heutigen Text); zusätzlich Fernleihe-Satz gestrichen, Kestin/Mollick-Beispiel nur online.
- Kernaussage 3 (Handschrift) ersetzt durch Bündel-Kernaussage. Zwei Schlüsselbegriffe, zwei Glossareinträge (Bündel, Autonomieschwelle).

**Kap. 2 sec-prompting-myths:** Report 5 (Wanjura et al., 2026) ein Satz im ersten Absatz; Queen & Zou (2026) ein Satz nach „Prompts aus dem Vorjahr …“.

**Working with AI / AI for Scientific Discovery / SciNet (alles in Kap. 3, keine anderen Kapitel berührt):**
- Wilmers et al. (2026): ein Satz im Kasten „Die KI vervielfacht die Abgaben“ (Druck) und ein Satz zu breiteren Rollen in `sec-organisation` (online).
- Hermle et al. (2026): ein Satz in 3.1 (Druck), Zahlen online nach der O*NET-Heatmap.
- SciNet: nur online, nach der O*NET-Heatmap.

## Druckwörter (scripts/zaehle_druck.py)

| Datei | vorher | nachher |
|---|--:|--:|
| Kap. 2 | 6.211 | 6.275 |
| Kap. 3 | 2.354 | 2.546 |
| Glossar | 3.137 | 3.242 |
| **Saldo** | | **+361** (≈ 2 Seiten) |

## Neue Einträge in references.json (geprüft 16.12.)

garicano2026messy (Upriver Press, ISBN 9798995221906), garicano2026bundle (CEPR DP 21453), kremer1993 (DOI 10.2307/2118400), wilmers2026working, hermle2026scientific, althoff2026scinet (v1.11.0; Urheberangabe aus GitHub-Repo lukasalthoff/scinet, im Repo keine CITATION-Datei), wanjura2026 (SSRN 6510758; Zahlen über die Wharton-Seite geprüft), queen2026shelflife.

## Offen

- PDF-Bau prüfen (S5), besonders Kap. 3 und Glossar.
- Patch Haltbarkeit (04.11.) für Kap. 5.3 / ez-k2-2 weiter nicht eingespielt (gehört nicht zu sec-prompting-myths).
- Kapitelangaben zu Messy Jobs am Buch prüfen, falls Seitenzitate gewünscht.
