"""Kurztitel nach Nature-Muster (10.12.2026).

1. Alle Abbildungs- und Tabellentitel auf zwei bis sechs Wörter kürzen; Detail bleibt in der Fußnote.
2. Unterschriften, die noch lang sind (aus main nach dem 14.11.), in Kurztitel + Fußnote umbauen.
3. Eingebettete Online-Elemente (Filme, Animationen, Spiele, Widgets) als nummerierte Abbildung
   mit Titel über dem Rahmen fassen; ID wie das Druck-Gegenstück, damit Verweise in beiden Ausgaben greifen.

Aufruf aus dem Repo-Wurzelverzeichnis: python3 -I notes/kurztitel-nature/apply.py
"""
import json, re, sys

TITEL = {
    "tbl-lernpfade": "Lernpfade durch das Buch",
    "tbl-mechanismen": "Didaktische Mechanismen des Buchs",
    "fig-video-stuetzraeder": "Film: Aufstieg und Ende der Prompt-Tricks",
    "fig-llm-nutzung-bloom": "Studierendengespräche mit Claude nach Bloom-Stufe",
    "tbl-buchuebersicht": "Aufbau des Buchs",
    "fig-qr-grundbegriffe": "Lernspiel: Grundbegriffe",
    "fig-harness-schichten": "Wachsende Umgebung um das Sprachmodell",
    "tbl-modell-harness-agent": "Modell, Harness und Agent",
    "fig-modellklassen": "Modellklassen nach Leistung und Datenkontrolle",
    "fig-abo-stufen": "Abo-Stufen der großen Anbieter",
    "fig-modellwahl-baum": "Entscheidungsbaum zur Modellwahl",
    "tbl-modellstand": "Modelle und Preisstufen, November 2026",
    "tbl-einschraenkungen": "Einschränkungen in didaktischen Prompts",
    "fig-qr-llm-rag-agent": "Lernspiel: LLM, RAG oder Agent?",
    "fig-chatbot-zu-agent": "Vom Chatbot zum Agenten",
    "fig-skills-handbuch": "Stufenweises Laden von Skills",
    "tbl-bausteine": "Bausteine einer dauerhaften Arbeitsumgebung",
    "fig-agenten-gedaechtnis": "Vier Stufen des Agentengedächtnisses",
    "fig-video-token-genres": "Film: Das nächste Token in neun Genres",
    "fig-onet-tasks": "Aufgaben von Lehrenden und Claude-Nutzung",
    "tbl-acemoglu": "Lehraufgaben: automatisiert, unterstützt, neu",
    "fig-ki-arbeitsweisen": "Fünf Arbeitsweisen mit KI",
    "fig-ki-durchspiel": "Eine Lehraufgabe in fünf Arbeitsweisen",
    "fig-spacing": "Zeitlich verteiltes Lernen (Spacing)",
    "fig-interleaving": "Gemischtes Lernen (Interleaving)",
    "fig-testing-effect": "Testgestütztes Lernen (Testing-Effekt)",
    "tbl-semester-simulator": "Annahmen des Semester-Simulators",
    "fig-semester-simulator": "Semester-Simulator",
    "tbl-stand-kap3": "Kernaussagen und Belege, Kapitel 4",
    "tbl-4d": "Kompetenzen des AI-Fluency-Modells",
    "fig-4d-kreislauf": "Der 4D-Kreislauf",
    "fig-qr-kompetenzrahmen": "Kompetenzrahmen im Vergleich (online)",
    "tbl-kompetenzrahmen": "Fünf KI-Kompetenzrahmen",
    "fig-performance": "Zeithorizont von KI-Agenten",
    "fig-scaling-laws": "Zwei Skalierungsgesetze",
    "fig-ki-kosten": "Kosten je Expertenfrage",
    "fig-tutor-kosten": "Semesterkosten eines Tutor-Bots",
    "tbl-doc-phases": "Dokumentation nach Arbeitsphasen",
    "tbl-llm-scale": "Grade der KI-Nutzung",
    "tbl-doc-tools": "Dokumentation nach Werkzeugen",
    "tbl-doc-reflection": "Reflexionstagebuch zur KI-Nutzung",
    "fig-interaction-types": "Interaktionsarten von Studierenden mit KI",
    "fig-gmeiner-pillars": "Vier Säulen KI-resistenter Aufgaben",
    "tbl-vier-saeulen": "Prüfungsformate nach den vier Säulen",
    "tbl-kurs-phasen": "Phasen der KI-Integration in einen Kurs",
    "fig-tutor-bot-bwl": "Tutor-Bot für BWL-Grundlagen",
    "tbl-suchtypen": "Typen von KI-Suchhelfern",
    "tbl-werkzeugtyp-phase": "Werkzeugtypen je Recherchephase",
    "tbl-paper-analysis-types": "Arten der Paper-Analyse mit KI",
    "tbl-schreibtrainer": "Schreibtrainer entlang der Abschlussarbeit",
    "fig-qr-schreibtrainer": "Schreibtrainer zum Kopieren (online)",
    "fig-video-making-of": "Film: Making-of eines Erklärvideos",
    "fig-video-ps2pal-ablauf": "Film: Ablauf des Physik-Tutors PS2 Pal",
    "tbl-bsp-uebersicht": "Beispiele des Kapitels",
    "fig-druck-lernsong-forecast": "Lernsong: Prognosefehler",
    "fig-druck-widget-linie": "Widget: Engpass in der Linie",
    "fig-littles-law": "Little's Law in drei Szenarien",
    "tbl-papier-im-raum": "Papierarbeit im Raum (Bok Center)",
    "fig-druck-fallstudie-kaya": "Teaser: Fallstudie Backhaus Kaya",
    "fig-bullwhip": "Bullwhip-Effekt in drei Szenarien",
    "tbl-prompts-online": "Prompts in der Online-Fassung",
    "fig-qr-prompt-sammlung": "Prompt-Sammlung (online)",
    "tbl-primer-weiche": "Vier Formate, vier Lehrziele",
    "fig-primer-eoq": "Animation: Optimale Bestellmenge",
    "fig-primer-folien": "Folie ohne und mit Regelwerk",
    "tbl-primer-lernsongs": "Vom Lehrziel zum Songtyp",
    "fig-primer-lernsongs": "Bauanleitung Lernsongs (online)",
    "tbl-primer-lernspiele": "Vom Lehrziel zum Spieltyp",
    "fig-primer-lernspiele": "Bauanleitung Lernspiele (online)",
    "tbl-modelluebersicht-online": "Modelle und Preisstufen (lebende Fassung)",
    "fig-detektor-duell": "Urteile eines Lehr-Detektors",
    # nur online, neu als Abbildung
    "fig-spiel-hoeher-tiefer": "Lernspiel: Höher oder tiefer",
    "fig-video-acemoglu": "Film: Aufgabenmodell an Lehraufgaben",
    "fig-podcast-forschende-ki": "Hörstück: Forschende über KI",
}
# Online-Titel, wo das Druck-Gegenstück nur ein QR-Code oder ein Standbild ist
TITEL_ONLINE = {
    "fig-qr-grundbegriffe": "Lernspiel: Grundbegriffe",
    "fig-qr-llm-rag-agent": "Lernspiel: LLM, RAG oder Agent?",
    "fig-detektor-duell": "Selbsttest: Detektor-Duell",
}
TITEL["fig-qr-grundbegriffe"] = "Lernspiel: Grundbegriffe (online)"
TITEL["fig-qr-llm-rag-agent"] = "Lernspiel: LLM, RAG oder Agent? (online)"

def lesen(f): return open(f, encoding="utf-8").read()
def schreiben(f, t): open(f, "w", encoding="utf-8").write(t)
def ersetze(t, alt, neu, f, n=1):
    k = t.count(alt)
    if k != n:
        sys.exit(f"{f}: erwartet {n}x, gefunden {k}x: {alt[:90]!r}")
    return t.replace(alt, neu)

# ---------- 2. lange Unterschriften in Kurztitel + Fußnote umbauen ----------
f = "kapitel01-einleitung.qmd"; t = lesen(f)
t = ersetze(t, ": Aufbau des Buchs: acht Kapitel in zwei Teilen, ein Ausblick und zwei Anhänge. Eigene Darstellung. {#tbl-buchuebersicht}",
            ": Aufbau des Buchs[^tab-buchuebersicht] {#tbl-buchuebersicht}\n\n[^tab-buchuebersicht]: Acht Kapitel in zwei Teilen, ein Ausblick und zwei Anhänge. Eigene Darstellung.", f)
schreiben(f, t)

f = "kapitel06-rollen.qmd"; t = lesen(f)
t = ersetze(t, "![Beispiel: Tutor-Bot für eine BWL-Grundlagenveranstaltung. Screenshot der Testversion](images/tutor-bot-beispiel-bwl-th.jpg){#fig-tutor-bot-bwl}",
            "![Tutor-Bot[^abb-tutor-bot-bwl]](images/tutor-bot-beispiel-bwl-th.jpg){#fig-tutor-bot-bwl}\n\n[^abb-tutor-bot-bwl]: Tutor-Bot für eine BWL-Grundlagenveranstaltung. Screenshot der Testversion.", f)
schreiben(f, t)

f = "kapitel07-artefakte.qmd"; t = lesen(f)
m = re.search(r"!\[(Linien-Widget aus dem Lieferkettenmodul[^\n]*?)\]\((images/druck/widget-linie\.png)\)\{(#fig-druck-widget-linie[^}]*)\}", t)
t = t.replace(m.group(0), f"![Widget[^abb-druck-widget-linie]]({m.group(2)}){{{m.group(3)}}}\n\n[^abb-druck-widget-linie]: {m.group(1)}")
schreiben(f, t)

f = "kapitel08-bauanleitungen.qmd"; t = lesen(f)
t = ersetze(t, ": Vier Formate, vier Lehrziele. Die Spalte rechts verweist auf die Bauanleitung. {#tbl-primer-weiche",
            ": Vier Formate, vier Lehrziele[^tab-primer-weiche] {#tbl-primer-weiche", f)
t = re.sub(r"(: Vier Formate, vier Lehrziele\[\^tab-primer-weiche\] \{[^\n]*\}\n)",
           r"\1\n[^tab-primer-weiche]: Die Spalte rechts verweist auf die Bauanleitung.\n", t, count=1)
# Druck-Divs: letzte Absatzzeile ist die lange Unterschrift
for fid, lab, anfang in [("fig-primer-eoq", "abb-primer-eoq-druck", "Die optimale Bestellmenge gleicht"),
                         ("fig-primer-folien", "abb-primer-folien-druck", "Dieselbe Aussage nach @chen2000quantifying, zweimal"),
                         ("fig-primer-lernsongs", "abb-primer-lernsongs", "Vollfassung der Bauanleitung für Lernsongs"),
                         ("fig-primer-lernspiele", "abb-primer-lernspiele", "Vollfassung der Bauanleitung für Lernspiele")]:
    m = re.search(r"(::: \{#" + fid + r" layout=[^\n]*\n(?:.*?\n)*?)(" + re.escape(anfang) + r"[^\n]*)\n:::\n", t)
    if not m: sys.exit(f"nicht gefunden: {fid}")
    neu = m.group(1) + f"X[^{lab}]\n:::\n\n[^{lab}]: {m.group(2)}\n"
    t = t.replace(m.group(0), neu, 1)
t = t.replace("anhang-primer.html#", "kapitel08-bauanleitungen.html#")
schreiben(f, t)

f = "modelluebersicht.qmd"; t = lesen(f)
m = re.search(r"^: Modelle und Preisstufen, lebende Fassung\. ([^\n]*?) \{#tbl-modelluebersicht-online\}", t, re.M)
t = t.replace(m.group(0), f": X[^tab-modelluebersicht-online] {{#tbl-modelluebersicht-online}}\n\n[^tab-modelluebersicht-online]: {m.group(1)}")
schreiben(f, t)

# ---------- 3. Online-Elemente als Abbildung fassen ----------
# (Datei, Kennzeichen im eingebetteten Element, ID); die kursive Beschreibungszeile darunter wird Fußnote.
EINBAU = [
    ("kapitel01-einleitung.qmd", 'id="genrefilm-kap02-stuetzraeder" src=', "fig-video-stuetzraeder"),
    ("kapitel01-einleitung.qmd", 'src="interactions/hoeher-tiefer-ki-aufgaben.html"', "fig-spiel-hoeher-tiefer"),
    ("kapitel02-grundlagen.qmd", 'src="interactions/llm-game-standalone.html"', "fig-qr-grundbegriffe"),
    ("kapitel02-grundlagen.qmd", 'src="interactions/harness-schichten.html"', "fig-harness-schichten"),
    ("kapitel02-grundlagen.qmd", 'src="interactions/modellwahl-baum.html"', "fig-modellwahl-baum"),
    ("kapitel02-grundlagen.qmd", 'src="interactions/llm-rag-agent-game.html"', "fig-qr-llm-rag-agent"),
    ("kapitel02-grundlagen.qmd", 'src="interactions/chatbot-zu-agent.html"', "fig-chatbot-zu-agent"),
    ("kapitel02-grundlagen.qmd", 'src="interactions/skills-handbuch.html"', "fig-skills-handbuch"),
    ("kapitel02-grundlagen.qmd", 'src="interactions/agenten-gedaechtnis.html"', "fig-agenten-gedaechtnis"),
    ("kapitel02-grundlagen.qmd", 'film=kap02-token-genres"', "fig-video-token-genres"),
    ("kapitel03-automation.qmd", 'id="vid-acemoglu-restrepo"', "fig-video-acemoglu"),
    ("kapitel03-automation.qmd", 'src="interactions/ki-arbeitsweisen-durchspiel.html"', "fig-ki-durchspiel"),
    ("kapitel04-lernmechanismen.qmd", 'src="interactions/semester-simulator.html"', "fig-semester-simulator"),
    ("kapitel05-4d-phasen.qmd", 'src="interactions/4d-kreislauf.html"', "fig-4d-kreislauf"),
    ("kapitel05-4d-phasen.qmd", 'src="interactions/ki-entwicklung.html?zeige=zeithorizont"', "fig-performance"),
    ("kapitel05-4d-phasen.qmd", 'src="interactions/scaling-laws.html"', "fig-scaling-laws"),
    ("kapitel05-4d-phasen.qmd", 'src="interactions/ki-entwicklung.html?zeige=kosten"', "fig-ki-kosten"),
    ("kapitel05-4d-phasen.qmd", 'src="interactions/tutor-kosten.html"', "fig-tutor-kosten"),
    ("kapitel06-rollen.qmd", 'id="podcast-forschende-ki"', "fig-podcast-forschende-ki"),
    ("kapitel06-rollen.qmd", 'id="vid-making-of"', "fig-video-making-of"),
    ("kapitel06-rollen.qmd", 'id="vid-ps2pal-ablauf"', "fig-video-ps2pal-ablauf"),
    ("kapitel07-artefakte.qmd", 'poster="interactions/media/lernsong-forecast-poster.webp"', "fig-druck-lernsong-forecast"),
    ("kapitel07-artefakte.qmd", 'src="interactions/line-widget.html"', "fig-druck-widget-linie"),
    ("kapitel07-artefakte.qmd", 'poster="interactions/media/kaya-teaser-poster.webp"', "fig-druck-fallstudie-kaya"),
    ("_einbau/detektor-duell-online.qmd", 'src="interactions/detektor-duell.html"', "fig-detektor-duell"),
]

def fasse(t, f, kenn, fid):
    L = t.split("\n")
    i = [k for k, l in enumerate(L) if kenn in l]
    if len(i) != 1: sys.exit(f"{f}: Kennzeichen {kenn!r} {len(i)}x")
    i = i[0]
    # Block bestimmen: umgebender ```{=html}-Block oder die einzelne Zeile
    a = i
    while a > 0 and L[a].strip() != "```{=html}" and i - a < 25: a -= 1
    if L[a].strip() == "```{=html}":
        e = i
        while L[e].strip() != "```": e += 1
    else:
        a = e = i
    # kursive Beschreibung direkt darunter (nach einer Leerzeile) wird Fußnote
    note = None; ende = e
    if e + 2 < len(L) and L[e + 1].strip() == "" and re.match(r"^\*[^*].*\*$", L[e + 2].strip()):
        note = L[e + 2].strip()[1:-1]; ende = e + 2
    lab = "abb-" + fid[4:] + "-online"
    titel = TITEL_ONLINE.get(fid, TITEL[fid])
    neu = [f'::: {{#{fid} fig-cap-location="top"}}'] + L[a:e + 1] + ["", titel + (f"[^{lab}]" if note else ""), ":::"]
    if note: neu += ["", f"[^{lab}]: {note}"]
    return "\n".join(L[:a] + neu + L[ende + 1:])

for f, kenn, fid in EINBAU:
    schreiben(f, fasse(lesen(f), f, kenn, fid))

# Generator des Detektor-Duells nachziehen (erzeugt _einbau/ neu)
f = "scripts/detektor-einbetten.py"; t = lesen(f)
t = t.replace("Urteile eines Lehr-Detektors über Texte von Menschen und KI[^abb-detektor-duell]", "Urteile eines Lehr-Detektors[^abb-detektor-duell]")
m = re.search(r'(online = """[^\n]*\n::: \{\.content-visible when-format="html"\}\n)(```\{=html\}\n.*?\n```)\n', t, re.S)
if m and "#fig-detektor-duell" not in m.group(0):
    t = t.replace(m.group(0), m.group(1) + '::: {#fig-detektor-duell fig-cap-location="top"}\n' + m.group(2) + "\n\nSelbsttest: Detektor-Duell\n:::\n", 1)
schreiben(f, t)

# ---------- 1. alle Titel kürzen ----------
FILES = ("index.qmd kapitel01-einleitung.qmd kapitel02-grundlagen.qmd kapitel03-automation.qmd "
         "kapitel04-lernmechanismen.qmd kapitel05-4d-phasen.qmd kapitel06-rollen.qmd kapitel07-artefakte.qmd "
         "kapitel07-appendix02-prompt-sammlung.qmd kapitel08-bauanleitungen.qmd modelluebersicht.qmd "
         "_einbau/detektor-duell-druck.qmd").split()
gesetzt = {}
for f in FILES:
    L = lesen(f).split("\n")
    for k, l in enumerate(L):
        # Bild: ![Titel[^lab]](...){#id
        m = re.match(r"^(\s*!\[)(.*?)(\[\^[\w-]+\]\]\([^)]*\)\{[^}]*#((?:fig)-[\w-]+))", l)
        if m and m.group(4) in TITEL:
            L[k] = m.group(1) + TITEL[m.group(4)] + l[len(m.group(1)) + len(m.group(2)):]; gesetzt[m.group(4)] = 1; continue
        # Tabelle: : Titel[^lab] {#tbl-id   bzw. ohne Fußnote
        m = re.match(r"^: (.*?)(\[\^[\w-]+\])?\s*\{(#tbl-[\w-]+)", l)
        if m and m.group(3)[1:] in TITEL:
            tid = m.group(3)[1:]
            L[k] = ": " + TITEL[tid] + (m.group(2) or "") + " " + l[l.index("{#tbl-"):]; gesetzt[tid] = 1; continue
        # Div-Abbildung: ::: {#fig-id ...}; Titelzeile = letzte Absatzzeile vor dem schließenden :::
        m = re.match(r"^:::+\s*\{#(fig-[\w-]+)([^}]*)\}", l)
        if m and m.group(1) in TITEL:
            d = 1; j = k + 1
            while j < len(L):
                s = L[j].strip()
                if re.match(r"^:{3,}\s*\S", s): d += 1
                elif re.match(r"^:{3,}\s*$", s):
                    d -= 1
                    if d == 0: break
                j += 1
            p = j - 1
            while L[p].strip() == "": p -= 1
            fn = re.search(r"(\[\^[\w-]+\])\s*$", L[p])
            online = 'fig-cap-location="top"' in m.group(2)
            ti = TITEL_ONLINE.get(m.group(1), TITEL[m.group(1)]) if online else TITEL[m.group(1)]
            if fn or L[p].startswith(("X[", "Selbsttest", ti)) or online:
                L[p] = ti + (fn.group(1) if fn else "")
                gesetzt[m.group(1)] = 1
            else:
                print("Div ohne Fußnote, Titelzeile unverändert:", f, k + 1, L[p][:80])
    schreiben(f, "\n".join(L))

fehlt = sorted(set(TITEL) - set(gesetzt))
print("gesetzt:", len(gesetzt), "fehlt:", fehlt)
