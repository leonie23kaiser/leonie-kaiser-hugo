---
name: blog-post
description: >-
  Geführter, mehrstufiger Ablauf für einen neuen Blogpost auf leoniekaiser.com — vom
  Redaktionsplan über Keyword-Check, Headline-Auswahl und Outline-Freigabe bis zum fertigen
  Text (inkl. Google Doc im Drive zum Korrekturlesen), Bildvorgaben und Hugo-Build-Check. Jeder Schritt
  wartet auf Leonies Freigabe, bevor der nächste beginnt. Use when: "nächsten Blogpost
  schreiben", "Post #<N> starten", "blog post erstellen", "weiter im Redaktionsplan", oder
  wenn ein Blogpost-Text fehlt/überarbeitet werden soll.
---

# blog-post — Geführter Blogpost-Workflow

Orchestriert die Erstellung eines einzelnen Journal-Beitrags für leoniekaiser.com in klaren,
einzeln freizugebenden Schritten. Dieser Skill schreibt keine eigenen Brand-Voice-Regeln —
er verweist auf die bestehenden Quelldateien, damit es **eine Wahrheit pro Thema** bleibt
(nicht duplizieren, wenn sich dort etwas ändert, gilt es hier automatisch mit).

**Quelldateien (immer zuerst lesen, in dieser Reihenfolge):**
1. `AGENTS.md` — Brand-Voice-Guard, kanonisch. Bei Konflikt gewinnt diese Datei.
2. `strategie/blog-konzept.md` — Redaktionsplan (18 Themen, Kategorien, Reihenfolge).
3. `strategie/blog-einzelkonzepte.md` — Einzelkonzept des jeweiligen Posts (Keyword-Vorschlag,
   Outline-Skizze, Bild-Ideen), falls für die Post-Nummer schon vorhanden.
4. `strategie/blog-konventionen.md` — Session-Learnings: verbotene Wörter/Phrasen, Struktur,
   Front-Matter-Schema, Artikel-Typografie.
5. `strategie/keyword-check.md` — Anleitung für den Keyword-Check (Tools, Ablauf, Report-Format).
6. `strategie/blog-post-prompt.md` — der ursprüngliche 2-Phasen-Schreibprompt (Ehrlichkeits-
   Regel, „Wie es NICHT klingen darf", Output-Schritte). Dieser Skill folgt seiner Struktur.

**Nicht verhandelbar, aus allen bisherigen Runden gelernt:**
- Kein übertriebener Experten-/Erfahrungsanspruch, keine pauschalen Abwertungen, keine
  Personifizierung von Institutionen, keine Verkaufsrhetorik-Phrasen, „verpflichten"
  vermeiden (auch verneint), „tool-agnostisch" nur intern — siehe `AGENTS.md` §9.
- **„Tool" ist die richtige Wortwahl für Software**, nicht „Werkzeug" (`AGENTS.md` §9,
  2026-08-Korrektur).
- Zahlen/Zitate nur mit echter, **ursprünglicher** Quelle — bei Sekundärquellen (z. B.
  Fachmagazin, das einen Report zusammenfasst) ehrlich als solche kennzeichnen, nicht dem
  Primärbericht zuschreiben, wenn er es nicht wörtlich sagt. Studie genau lesen, bevor sie
  zitiert wird: welche Region/welcher Zeitraum/welche Methodik genau, nicht aus dem
  Titel/der Überschrift raten. Eine US-Studie nicht als „Trend zeichnet sich hierzulande
  ähnlich ab" umdeuten, wenn dafür kein Beleg vorliegt.
- **Keine unbelegten technischen Behauptungen darüber, wie Google/Suchmaschinen/externe
  KI-Systeme (ChatGPT, Perplexity, Claude, Gemini …) genau funktionieren** — vor allem
  nicht, wenn dahinter eigentlich nur ein plausibel klingender Mechanismus vermutet wird.
  Im Zweifel vorsichtiger formulieren („kann", „hängt unter anderem ab von") statt einer
  konkreten Funktionsweise (siehe `AGENTS.md`, Abschnitt „Vorsichtige Kausalaussagen,
  Aufzählungen & Zitierfähigkeit", 2026-09-Fallbeispiele aus dem Post-7-Lektorat).
- **Google-Suche und externe KI-Assistenten nicht als „dieselbe Quelle"/„dieselbe
  Grundlage" darstellen** — sie funktionieren technisch unterschiedlich. Gemeinsamer
  Nenner ist die Voraussetzung (aktuelle, eindeutige, öffentlich auffindbare
  Informationen), nicht der Mechanismus.
- **Keine zu präzisen Zeiträume/Zahlen ohne Beleg** („in zehn Minuten fertig", „nach
  sechs bis zwölf Wochen zeigt sich ein Effekt") — außer bei Fristen mit echter
  Rechtsgrundlage (EU-AI-Act-Stichtage, DSGVO-Fristen), die bleiben exakt.
- **Vor Abgabe auf Wiederholung prüfen:** Kommt derselbe Kerngedanke in zwei Absätzen nur
  anders verpackt vor, kürzen statt stehen lassen — lieber 20–30 % knapper.
- **EU-AI-Act-Aussagen nicht vereinfachen, wo es zu Fehlaussagen führt** (2026-09-Fachlektorat
  Post #5): Risikostufen nicht als feste Skala „minimal bis hoch" darstellen, sondern über
  verbotene Praktiken/Hochrisiko-Anwendungen/Transparenzpflichten; Hochrisiko in
  Gesundheitspraxen nicht kategorisch ausschließen (Diagnostik-/Medizinprodukt-Bezug bleibt
  Sonderfall, unabhängig von Praxisgröße); Art.-50-Kennzeichnungspflicht für generierte
  Inhalte kontextabhängig formulieren, nicht pauschal für alle Bild/Ton/Video-Inhalte;
  Übergangsfristen (Art. 50 bis 2.12.2026 für Alt-Systeme) und GPAI-Anbieterpflichten
  (seit 2.8.2025) mitdenken, wenn eine Zeitleiste dargestellt wird — sonst wirkt sie
  unvollständig.
- **AV-Vertrag-Begründung an die tatsächliche DSGVO-Rolle koppeln**, nicht an „könnten
  indirekt Gesundheitsdaten im Spiel sein": Immer prüfen/formulieren, ob der Anbieter
  personenbezogene Daten im Auftrag verarbeitet.
- **Keine Compliance-Garantie-Sprache**: „auf der sicheren Seite", „diese Sorge ist vom
  Tisch", „das reicht für die meisten Praxen", „Ja, mit den richtigen Vorkehrungen" als
  pauschale Freigabe für KI-Einsatz — stattdessen einzelfallbezogene Prüfkriterien nennen
  (welche Daten, welcher Zweck, wer prüft die Ergebnisse).
- **Grammatik: „die DSGVO" ist feminin** — „zur DSGVO", niemals „zum DSGVO".
- **Keine bestimmten Messenger-Kanäle (z. B. WhatsApp) im Gesundheitskontext als
  selbstverständliche Lösung nennen**, wenn Datenschutz-Fokus die eigene Positionierung
  ist — neutral „Messenger-Dienste" oder „verschiedene Kanäle" schreiben.
- **CTA-Verben wie „feststellen" vermeiden** (klingt nach externer Diagnose/Bewertung von
  außen) — stattdessen konkrete Fragen nennen, die die Potenzialanalyse beantwortet.
- **Keine technische Zentralisierung versprechen** („Bündeln aller Kanäle an einem Ort"),
  wenn eigentlich nur eine klare Zuständigkeits-/Dokumentationsregel gemeint ist, die auch
  ohne neues Tool funktioniert.

(Leonie, 2026-09-26 — aus dem fachlichen Lektorat zu Post #5 „EU AI Act
Zeitplan" und Post #1 „Ohne mich läuft hier nichts".)

- **Automatisierte Abläufe (Wartelisten, Erinnerungen) nicht als Erfolgsgarantie
  darstellen** (2026-09-Fachlektorat Post #2): „füllt automatisch", „von selbst",
  „wer zuerst zusagt, bekommt ihn" klingt nach Automatisierungsgarantie und kann bei
  Wartelisten zudem Datenschutz-/Fairnessfragen aufwerfen (mehrere Personen gleichzeitig
  anschreiben, Priorisierung sichtbar machen). Stattdessen: „die Praxis legt vorab fest,
  nach welchen Kriterien … vergeben werden", „kann … versendet werden".
- **Wirkungsversprechen zu Erinnerungszeitpunkten/Maßnahmen ohne Quelle abschwächen**
  („bringt die größte Wirkung" → „ist für viele Praxen ein sinnvoller Ausgangspunkt").
- **Ausfallhonorar/Gebühren nicht als feste Regel oder automatische Rechtsfolge
  darstellen** — Höhe, Frist und Zulässigkeit hängen von einer klaren Vorabvereinbarung
  und den geltenden rechtlichen Vorgaben ab, nicht von einer pauschalen Branchenüblichkeit
  allein. Zahlungsmodalitäten „haben sich bewährt" vermeiden, wenn keine rechtliche
  Gestaltungsempfehlung gemeint ist.
- **Gesundheitsdatenbezug über den Kontext begründen, nicht pauschal per Artikelverweis**:
  „betrifft Gesundheitsdaten, sobald erkennbar ist … (Art. 9 DSGVO)" ist zu absolut —
  besser „kann der Kontext bereits erkennen lassen, dass … in Anspruch genommen wird,
  entsprechend datensparsam verarbeiten".
- **Datenschutz bei Drittanbietern (Messenger, SMS) nicht auf Serverstandort + AV-Vertrag
  verkürzen** — Meta-Daten, Zugriffsmöglichkeiten, Drittlandbezüge und die konkrete
  Nutzung gehören zur Prüfung dazu; ein AV-Vertrag „schafft" allein keine Konformität.
- **Zielgruppenbezeichnung innerhalb eines Posts konsistent halten**: einmal für
  „Kundschaft“ (oder eine andere Bezeichnung) entscheiden und durchgängig verwenden,
  nicht zwischen „Kundin/Kunde“, „Kundschaft“, „Patientin“ wechseln.
- **Branchenreport Physiotherapie korrekt attribuieren**: ETL ADVISION **und TT-DIGI**
  (nicht nur ETL ADVISION), als „Quelle: …“-Hinweis kennzeichnen.

(Leonie, 2026-09-27 — aus dem fachlichen Lektorat zu Post #2 „No-Shows
senken".)

- **Anonymisierung nicht auf „Name weglassen“ verkürzen** (2026-09-Fachlektorat Post #3):
  „Wo der Name fehlt, fehlt auch der Personenbezug“ ist zu absolut — Re-Identifizierung
  über Kontext (seltene Diagnose, kleine Praxis) bleibt möglich. Richtig: „Wenn
  Informationen so verändert werden, dass eine Person weder direkt noch indirekt
  identifiziert werden kann, liegen keine personenbezogenen Daten mehr vor. Das bloße
  Entfernen eines Namens reicht dafür nicht immer aus.“
- **Kostenlos/persönlich vs. Business/Enterprise/API sauber trennen**, nicht als
  „Team-Variante“ (OpenAI hat ChatGPT Team in ChatGPT Business umbenannt). Trainings-
  Abschaltung, AVV/DPA und Aufbewahrungsfristen sind **produktspezifisch** — nicht
  pauschal „bei Business ist alles Teil des Angebots“ behaupten, sondern „lässt sich in
  der Regel abschließen/einstellen, geprüft werden muss es trotzdem“.
- **EU-Hosting ist keine pauschale Standardempfehlung** — Speicherort ist nur ein Faktor
  neben Vertragspartei, Unterauftragsverarbeitern, Drittlandtransfers und vertraglichen
  Schutzmechanismen. Bei besonders sensiblen Daten lieber „datensparsame, klar
  abgegrenzte Anwendungsfälle ohne personenbezogene Gesundheitsdaten“ als ersten Schritt
  empfehlen statt einer Tool-Empfehlung.
- **„Ohne AVV keine Rechtsgrundlage“ ist zu absolut** — ein AVV ist nur nötig, wenn der
  Anbieter tatsächlich als Auftragsverarbeiter personenbezogene Daten verarbeitet;
  richtig: „ist in der Regel erforderlich, wenn … Welche Regelung passt, hängt vom
  konkreten Anbieter und Einsatz ab.“
- **Keine pauschale Verschlüsselungs-Garantie** („seriöses Tool ist ohnehin
  verschlüsselt“) — Transportverschlüsselung ist ein Prüfpunkt, kein automatisches
  Qualitätsmerkmal, und ersetzt nicht Datenminimierung/Vertragsgestaltung.
- Bei produktspezifischen technischen Details (UI-Schalternamen, Aufbewahrungsfristen)
  einen Hinweis ergänzen, dass sich die genaue Bezeichnung/der genaue Wert ändern kann —
  Anbieter-Oberflächen und -Policies verändern sich schneller als der Blogpost.

---

## Ablauf (jeder Schritt wartet auf Leonies Antwort, bevor der nächste beginnt)

### Schritt 1 — Redaktionsplan & Thema bestätigen
- `strategie/blog-konzept.md`, Abschnitt „Die ersten 18 Beiträge" öffnen.
- Wenn Leonie eine Post-Nummer nennt: Titel, Kategorie, Primär-Keyword-Vorschlag und
  Hub-Link aus der Tabelle zusammenfassen und **kurz bestätigen lassen**, bevor es weitergeht
  (Themen können sich seit dem letzten Blick verschoben haben — siehe Merge-Historie).
- Wenn keine Nummer genannt wird: den nächsten offenen Post in Reihenfolge vorschlagen.
- Prüfen, ob unter `strategie/blog-einzelkonzepte.md` schon ein Einzelkonzept für diesen Post
  existiert — falls ja, dessen Keyword-Vorschlag und Bild-Ideen als Ausgangspunkt nehmen.

### Schritt 1b — Einzelkonzept erarbeiten (nur falls in Schritt 1 keins gefunden wurde)
- Gleiche Struktur wie die bestehenden Einzelkonzepte zu #1–#3 (siehe `blog-einzelkonzepte.md`):
  Eckdaten (Primär-Keyword-Vorschlag, Long-Tail, Target Intent, Format/Länge, Kategorie),
  interne Links, Content-Gap/einzigartiger Winkel, H1/H2/H3-Outline-Skizze,
  Meta-Description-Entwurf, Bild-Ideen.
- Rohmaterial: `service-katalog.md` (Bausteine/Szenarien), `data/branchen.yaml` (Schmerz/
  Usecases/FAQ der passenden Leistungsseite), `AGENTS.md` §10 (O-Töne), vorhandene
  Keyword-Recherche in `keyword-research-2026-07.md` Anhang B (falls dort ein passendes
  Themen-Cluster existiert).
- **Muss vor dem Keyword-Check stehen**, nicht danach — der Primär-Keyword-Vorschlag und die
  Outline-Skizze liefern erst die Grundlage, aus der sich sinnvolle Seed-Begriffe für Schritt 2
  ableiten lassen. (Leonie, 2026-08.)
- Nach Fertigstellung in `blog-einzelkonzepte.md` ergänzen (dauerhafte Ablage, gleiche Datei,
  nicht neu anlegen).
- **Immer den vollständigen Einzelkonzept-Inhalt direkt im Chat zeigen** (nicht nur „ist in
  der Datei ergänzt" melden) und auf Leonies Freigabe warten, bevor es mit Schritt 2
  weitergeht — auch bei künftigen Posts #5–#18. (Leonie, 2026-08.)

### Schritt 2 — Keyword-Check anstoßen
- 4–6 **Seed-Begriffe** zum Thema vorschlagen (aus dem Redaktionsplan-Keyword abgeleitet).
- Das Report-Template aus `strategie/keyword-check.md` ausgeben (Kurzform ab dem zweiten Mal,
  volle Anleitung nur, wenn Leonie explizit danach fragt oder es ihr erstes Mal ist).
- **Ergebnisse aus dem Repo statt Copy-Paste:** Die Keyword-Entscheidung entsteht im
  separaten Keyword-Thread (Skill `post-keyword-recherche`) und wird dort nach
  `strategie/keyword-research-*.md` committet und auf `main` gepusht. Deshalb vor dem
  Warten und jedes Mal, wenn Leonie „Keyword-Check ist fertig" sagt: `git fetch origin main`
  (bei Rückstand `git merge --ff-only origin/main`) und in den `strategie/keyword-research-*.md`
  nach einem Abschnitt `## Post #N` mit „Finale Keyword-Entscheidung" suchen. Gibt es ihn,
  kurz zusammenfassen (Primär-Keyword, Long-Tail, Begründung), Leonie fragen, ob das
  übernommen werden soll, und dann weiter mit Schritt 3. Sie muss nichts kopieren.
- Gibt es noch keinen Abschnitt: **Stopp. Auf Leonies Testergebnisse warten** — nicht
  selbst weiterschreiben.

### Schritt 3 — 3 Headline-Vorschläge
- Erst nachdem die Keyword-Ergebnisse da sind (im Chat oder im Repo, siehe Schritt 2):
  Primär-Keyword + Long-Tail auswählen und
  **3 Headline-Varianten** vorschlagen (Keyword natürlich integriert, ≤ 60 Zeichen wo möglich).
- Auf Leonies Auswahl/Feedback warten.

### Schritt 4 — Outline zeigen
- H2/H3-Gliederung passend zum gewählten Titel und Einzelkonzept skizzieren (keine
  Fließtext-Passagen, nur Struktur + 1 Stichwort pro Abschnitt).
- **Stopp. Auf Feedback warten**, bevor der Volltext entsteht — Struktur-Änderungen sind vor
  dem Schreiben billiger als danach.

### Schritt 5 — Volltext schreiben
- Nach `strategie/blog-post-prompt.md` (Struktur, Länge nach Beitragsart, Ehrlichkeits-Regel,
  „Wie es NICHT klingen darf") und `AGENTS.md` (Brand Voice, Wort-Blacklist).
- Front-Matter komplett gemäß Schema in `blog-konventionen.md` §5 (`slug` **immer** explizit,
  `description` 140–160 Zeichen **die das Thema transportiert, nicht nur „wer bin ich"**,
  `draft: true`).
- FAQ-Block nur wenn er echten SEO/GEO-Wert hat (bei stark persönlichen Posts optional).

### Schritt 6 — Text + Kurzzusammenfassung + Google Doc gemeinsam liefern
- **Immer alle drei zusammen ausgeben:** den vollständigen Beitragstext, die `description`
  (die Kurzzusammenfassung, die auf der Seite oberhalb des Titelbilds erscheint — sichtbar im
  Chat, nicht nur im Front-Matter versteckt) **und** das Google Doc zum Korrekturlesen.
  (Leonie, 2026-08; Format seit 2026-12: Google Doc statt Word.)
- **Google-Doc-Export gehört hierher, nicht ans Ende:** Zweck ist Korrekturlesen des Texts, das
  passiert direkt bei der Textabgabe, nicht erst nach Bildern/Build-Check. Das Doc wird
  **direkt in Leonies Google Drive angelegt** (Drive `create_file`, aus HTML umgewandelt, privat,
  nichts geteilt). Genaue Schritte, Titelschema und Schutzregeln stehen im Skill
  `blog-lektorat`, Abschnitt A, Schritt 5: dort nachlesen, nicht hier neu erfinden. Kurz:
  1. Text als Markdown zusammenstellen (H1 = Titel, darunter die Kurzzusammenfassung, dann der
     Beitragstext; Front-Matter und HTML-Kommentare entfernen), mit `pandoc ... -t html5`
     nach HTML wandeln.
  2. Vorher per Drive-Suche prüfen, ob es zu diesem Post schon ein Doc „Lektorat · …“ gibt.
     Bestehende Docs nie überschreiben, nie ändern, nie in den Papierkorb. Bei neuer
     Überarbeitungsrunde Leonie fragen, ob ein neues Doc mit neuem Datum angelegt wird.
  3. Titel: „Lektorat · Post #<N> · <Post-Titel> · <JJJJ-MM-TT>“, damit der Skill `blog-lektorat`
     es später wiederfindet.
  4. Danach das Doc mit Drive `read_file_content` lesen und prüfen, dass kein Absatz beim
     Umwandeln verloren ging. Den Titel als Link im Satz nennen.
  5. Vor dem ersten Drive-Aufruf den Skill `google-workspace` laden.
- Word nur, wenn Leonie es ausdrücklich will (Weg dafür: `blog-lektorat`, „Alternativ Word").
- Bei späteren Text-Überarbeitungsrunden (nach Feedback) das Doc erneut anlegen, wenn sich der
  Text spürbar geändert hat. (Leonie, 2026-08 — Korrektur: ursprünglich war das Schritt 8,
  ergibt aber nur beim Textentstehen Sinn.)

### Schritt 7 — Bildvorgaben (erst jetzt, nach dem Text)
- Bewusst **nach** dem fertigen Text, nicht davor — Bildideen müssen zum tatsächlichen Winkel
  passen, der sich durch Leonies Feedback in Schritt 4/5 noch verschoben haben kann.
- **Zuerst selbst in `src/growthtogether.at/assets/images/blog/` nachschauen**, ob für diesen
  Post schon ein Bild liegt. Falls ja: direkt verwenden (inkl. Eintrag in `CREDITS.md`, falls
  dort noch nicht vermerkt), nicht erst nachfragen oder ein neues Bild vorschlagen. Erst wenn
  dort nichts Passendes liegt, Hero + optional 1 Zwischenbild vorschlagen. (Leonie, 2026-08.)
- **Namensschema für neue Bilddateien:** `<Autor/Quelle>-<Keyword>-post<N>.png`, z. B.
  `kaspars-grinvalds-terminkalender-post2.png` (siehe `assets/images/blog/CREDITS.md`).
  So sieht Leonie am Dateinamen sofort, ob ein Bild eines bestimmten Autors/einer Quelle
  schon verwendet wurde, bevor sie es erneut hochlädt. Legt Leonie eine Datei mit anderem
  Namen ab, beim Einbauen ins Front-Matter umbenennen (Original-Datei per `git mv`, damit
  die Historie erhalten bleibt) und `CREDITS.md` entsprechend aktualisieren. **Diese
  Umbenennung sofort nach `main` mergen/pushen, nicht nur auf dem Arbeits-Branch lassen** —
  Leonie verwaltet `assets/images/blog/` direkt über GitHub und lädt Bilder auch dort hoch,
  der Ordner muss auf `main` also immer aktuell benannt sein, unabhängig vom Draft-Status
  des zugehörigen Blogposts (Bild-Umbenennung ist reine Ordnung, kein „live schalten").
  (Leonie, 2026-08 — Korrektur: Umbenennung blieb einmal fälschlich nur auf dem Branch.)
- **Hero + 1 Zwischenbild als fertige, kopierfähige Bildaufträge liefern — nach dem Skill
  `bildstil`** (`.claude/skills/bildstil/SKILL.md`, dort Stilblock, Vorlagen und Beispielauftrag
  lesen). Jeder Auftrag besteht aus: einem konkreten Motiv in zwei bis drei Sätzen, dem
  Stilblock (Block A) unverändert und der Ausschlussliste. Keine reinen Suchbegriffe, keine
  englischen Stock-Foto-Phrasen. Leonie lässt das Bild im Bildwerkzeug erzeugen und lädt es
  ins Repo; danach `cover`/`coverAlt`/`coverCredit` im Front-Matter ergänzen. (Leonie, 2026-12.)
  - **Hero:** Vorlage 1 „Titelbild", 3 oder 4 aus `bildstil`, je nach Hero-Typ (Querformat
    16 zu 9, rund ein Drittel ruhige Fläche). Das Motiv passt zum tatsächlichen Winkel des Posts.
  - **Hero-Typ wechseln (Leonie, 2026-12):** Auf der Blog-Übersicht stehen alle Heros
    nebeneinander, sie dürfen nicht gleich wirken. Bildtyp **nach Thema des Posts** wählen,
    aber **nie denselben Typ wie bei den letzten zwei Posts**. Typen: (1) Person in der
    Praxis (Foto, Vorlage 1), (2) Stillleben als Sinnbild (Vorlage 4, im Stil der
    Ankerkern-Blogbilder: wenige einfache Gegenstände auf Holztisch, ein Petrol-Akzent, kein
    Mensch; passende Sinnbilder z. B. Sanduhr, Waage, Schublade, Schlüssel, Terminblock,
    Pflanze, nicht Schloss oder Schutzschild), (3) Detail ohne Gesicht (z. B. Hände,
    Terminbuch, Pflanze; Vorlage 3). Vorher in `CREDITS.md` und `strategie/bild-prompts.md`
    nachsehen, welcher Typ zuletzt kam. Bei Typ 1 und 3 die **Praxisart nach dem Segment des
    Posts** wählen (Physiotherapie, Ergo, Osteopathie, Podologie, Ernährungsberatung,
    Heilpraktik/TCM, Hebammen, Massage, Logopädie, privatärztliches Gesundheitszentrum,
    private Zahnmedizin; siehe `strategie/segmente.md`), nicht immer Physiotherapie. Alle Typen müssen als Reihe zusammenpassen (gleiche
    Farbwelt, gleiches Licht, wiederkehrende Elemente, siehe Grundsatz in `bildstil`), die
    Bilder dürfen verschieden sein, aber nicht willkürlich wirken.
  - **Zwischenbild im Fließtext:** je nach Inhalt Vorlage 2 „Schaubild" (flache Vektorgrafik,
    drei bis vier Symbole, ohne Text, Querformat 16 zu 9) oder Vorlage 3 „Detail- oder
    Personenbild" (Foto im Nahbereich, Hochformat 4 zu 5). Enthält der Post konkrete Zahlen
    oder Daten (z. B. eine Zeitleiste), diese im Auftrag nennen, damit Grafik und Fließtext
    stimmen. Die Beschriftung setzt Leonie selbst später, weil im Bild keine Schrift
    vorkommen darf.
  - **Gegen bisherige Heros abgrenzen:** vorher `assets/images/blog/CREDITS.md` und
    `strategie/bild-prompts.md` ansehen. Setting, Körperhaltung und Perspektive anders wählen
    als bei den bisherigen Hero-Bildern (Person am Tresen oder Schreibtisch mit Tablet oder
    Laptop ist schon mehrfach belegt; Alternativen: stehend, anderes Setting, andere
    Perspektive). Den neuen Auftrag zusätzlich in `strategie/bild-prompts.md` unter dem Post
    festhalten, wie dort vorgesehen.
  - **Referenzbilder:** Gibt Leonie eigene Bilder mit, die Referenzzeilen und die Regeln aus
    Block C von `bildstil` verwenden. Im Bild erscheinen nur erfundene Personen, nicht
    Leonies Gesicht.
- **Für jedes Bild (Cover wie Zwischenbild) immer einen ALT-Text mitliefern** — der Text, der
  angezeigt wird, falls das Bild nicht lädt, und der von Screenreadern vorgelesen wird. Kommt
  ins `coverAlt`-Feld bzw. `alt`-Attribut, nicht optional. (Leonie, 2026-08.)
- (Falls Stockfoto/KI-generiert) Bildunterschrift mit Quelle liefern — bei KI-generierten
  Bildern als „© KI-generiert mit ‹Tool›, ‹Jahr›" (siehe `assets/images/blog/CREDITS.md`).
- Mobile Kartenansicht (`/blog/`-Übersicht) und Post-Seite jeweils per Screenshot prüfen,
  sobald ein echtes Bild vorliegt.

### Schritt 8 — Build-Check
- `hugo --source src/growthtogether.at -D --buildFuture --minify --quiet` — muss fehlerfrei
  durchlaufen. Prüfen: Post rendert unter `/blog/<slug>/`, Titel/Überschriften/interne
  Links/CTA-Box vorhanden, Cover korrekt (falls gesetzt).
- Bei Zweifeln an Layout/Abstand: kurz mit Playwright-Screenshot verifizieren, nicht raten.

### Schritt 9 — Übergabe
- **Nicht deployen, nicht nach `main` mergen** ohne Leonies ausdrückliches Go — Draft bleibt
  auf dem Branch (`draft: true`), sie sichtet zuerst.
- Kurz-Report: gesetzte/offene interne Links, Titel-/Slug-Entscheidung, Build-Ergebnis, Datei-
  pfad, offene Punkte.
- Erst wenn Leonie „live schalten"/„deployen" sagt: `draft: false`, committen, nach `main`
  pushen — das löst automatisch Build + Deploy + die HITL-Notify-GitHub-Issue aus
  (`.github/workflows/deploy-pages.yml`, Job `notify`). Vor dem Push nach `main` immer erst
  `git fetch origin main` und bei Abweichungen mergen (Konflikte einzeln mit Leonie klären,
  nicht automatisch auflösen, wenn beide Seiten inhaltlich widersprechen).

---

## Wann diesen Ablauf NICHT von vorn durchlaufen

- **Reines Feedback zu einem bestehenden Post** (Formulierung, Struktur, Bild) → direkt die
  betroffene Stelle ändern, nicht wieder bei Schritt 1 anfangen.
- **Nur der Redaktionsplan soll sich ändern** (Reihenfolge, neue Themen) → das ist
  `blog-konzept.md` direkt bearbeiten, kein Blogpost-Ablauf.
