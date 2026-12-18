# Umsetzungspläne pro Leistung

*Ergänzung zu `service-katalog.md`: dort steht WAS angeboten wird, hier das WIE —
Schritt für Schritt, mit welchen Tools, welcher Aufwand. Wird laufend ergänzt, sobald eine
Leistung konkret durchdacht ist. Stand: 2026-12-12.*

---

## Tool-Zuordnung je Leistungsbaustein (Überblick)

*Antwort auf die Frage „Was brauche ich wirklich, um das anzubieten?" — pro Baustein aus
`service-katalog.md`, inklusive Werkzeugen, die keine KI sind. Tool-Bewertung
(Kernwerkzeug/Bei Bedarf/Kennen) aus der offiziellen Kurs-Tool-Übersicht
(`ki-consultant-lehrgang/00-allgemein/KI-Consultant-12_Tool-Uebersicht.pdf`, Stand
01.12.2026), ergänzt 18.12.2026. **Grundsatz: der Praxis nie mehr als ein sichtbares Tool
pro Baustein zumuten** — alles Technische (n8n, Pseudonymisierung, Gateway) läuft
unsichtbar im Hintergrund bei dir, die Praxis sieht nur das Ergebnis (E-Mail, Kalender,
Dokument).*

### 1 · Termine & Anfragen

| Baustein | Dein Werkzeug (unsichtbar) | Sichtbar für die Praxis | Hinweis |
|---|---|---|---|
| Online-Terminbuchung | — | **Cal.com** (Kernwerkzeug, Open Source) oder das bestehende System der Praxis | in Bestandssystem integrieren, kein Parallel-Tool aufzwingen |
| Automatische Terminerinnerungen | **n8n** (Kernwerkzeug) | E-Mail/SMS, kein neues Login für die Praxis | |
| KI-Erstbeantwortung + E-Mail-Assistent | **n8n** (Workflow) + **Claude** (Kernwerkzeug, Textentwurf) | nichts Neues — Antwortentwurf landet im gewohnten Postfach | bei Klasse-4-Inhalten: Pseudonymisierungs-Workflow, siehe unten |
| Chat-Assistent Website | Chatbase oder moin.ai (Bei Bedarf, deutsche Server) | ein Chat-Widget auf der Website | nur allgemeine Infos, nie Gesundheitsdaten |

### 2 · Dokumentation & Wissen

| Baustein | Dein Werkzeug | Sichtbar für die Praxis | Hinweis |
|---|---|---|---|
| Notizen strukturieren | **Claude** (Kernwerkzeug) + ggf. Gemini-Meeting-Notizen/Fireflies (Bei Bedarf) | strukturiertes Protokoll zum Gegenlesen | bei Diktat mit Behandlungsinhalt: Datenklasse 4 prüfen |
| Vorlagen-Bibliothek | Claude (Textentwürfe) | fertige Vorlagen in Word/Google Docs | kein neues Tool für die Praxis |
| Digitales Praxis-Handbuch | **Scribe** (Bei Bedarf — „gut für Praxis-Abläufe und Onboarding") + Ablage in Google Workspace/Notion | ein Handbuch-Dokument | |

### 3 · Nachsorge & Kundenbindung

| Baustein | Dein Werkzeug | Sichtbar für die Praxis | Hinweis |
|---|---|---|---|
| Nachsorge-Sequenzen, Reaktivierung, Bewertungsanfragen | **n8n** (Kernwerkzeug) + Google Workspace/E-Mail-Versand | E-Mails im gewohnten Erscheinungsbild | Mailchimp laut Kurs nur „Bei Bedarf" — US-Anbieter, Datenschutz vorher prüfen |

### 4 · Sichtbarkeit

| Baustein | Dein Werkzeug | Sichtbar für die Praxis | Hinweis |
|---|---|---|---|
| Content-Bausteine | Claude + **Brand Voice Generator** (Kernwerkzeug, einmal erstellen) | fertige Textbausteine | |
| Bild-/Grafikvorlagen | **Canva** (Kernwerkzeug) | Vorlagen zum Selbst-Befüllen | |
| AI-Suchpräsenz-Check / SEO-Audit | ChatGPT/Perplexity (Kernwerkzeug, Recherche) | ein Befund-Dokument | Details: UP-01/UP-02 unten |

### Technische & rechtliche Basis (Querschnitt, jedes Projekt)

| Aufgabe | Dein Werkzeug | Quelle |
|---|---|---|
| Datenklassen/Betriebsstufen bestimmen | eigene Entscheidungshilfe | `datenklassen-und-anbieter.md` |
| Anbieter-Check vor jedem Vertrag | Checkliste aus dem Kurs | `ki-consultant-lehrgang`, Termin 13 |
| EU-AI-Act-Einstufung | **Agentenchecker** (Smart Hub, Bei Bedarf) | Kurs-Tool-Übersicht |
| Pseudonymisierung (Klasse 4, Stufe ≤3) | **n8n**-Workflow „Pseudonymisierung vor dem Modell" | `ki-consultant-lehrgang`, Termin 13, Datei `KIC12-T13-n8n-Pseudonymisierung.json` |
| Schulung „KI sicher im Praxisalltag" | eigenes Material, ggf. **Kahoot** (Bei Bedarf, Quiz) | |

### Zu n8n: lohnt sich das Spezialisieren?

**Ja.** n8n ist in der Kurs-Tool-Übersicht selbst als **Kernwerkzeug** eingestuft
(„Workflows und KI-Agenten, selbst hostbar"), und der offizielle Pseudonymisierungs-Workflow
aus Termin 13 ist exakt für sensible Daten gebaut — das ist genau dein Fall. Wichtig: **n8n
ist für die Praxis unsichtbar** — es läuft bei dir im Hintergrund, die Praxis sieht nur das
Ergebnis. Das Tool-Überladungs-Risiko entsteht nicht durch n8n selbst, sondern nur, wenn
zusätzlich noch ein *sichtbares* Tool pro Baustein dazukommt. Langdock ist kein Ersatz für
n8n, sondern optional eine zweite, separate Empfehlung: falls eine Praxis selbst einen
DSGVO-konformen Chat-Zugang für ihr Team möchte (nicht für eine bestimmte Automatisierung),
kann Langdock das sein — unabhängig davon, ob du n8n im Hintergrund nutzt.

---

## UP-01 — AI-Suchpräsenz-Check (GEO)

**Gehört zu:** Service-Katalog, Leistungsbereich *4 · Sichtbarkeit* → bestehender Punkt
„Auffindbarkeit in KI-Suchen (GEO)".

**Ziel:** Prüfen, was ChatGPT, Perplexity, Gemini und Google AI Overviews über die Praxis
sagen — fehlende, falsche oder veraltete Angaben (Öffnungszeiten, Leistungen, Standort,
Ansprache) finden, bevor eine Anfragende Person danach fragt und eine falsche Antwort
bekommt.

**Datenbasis:** ausschließlich öffentliche Informationen (Website, Google-Profil,
vorhandene KI-Antworten) — keine Patientendaten.

**Ablauf:**
1. Prompt-Set festlegen: 10–15 realistische Fragen, die eine KI zur Praxis beantworten
   könnte („Physiotherapie in X, die auch Y behandelt", „Öffnungszeiten Praxis Z" …) —
   abgeleitet aus echten Anfragen, falls vorhanden, sonst aus der Positionierung.
2. Jede Frage einmal mit ChatGPT (kostenlos) stellen und die Antwort dokumentieren
   (Screenshot/Copy). Bei Bedarf zusätzlich Semrush AI Visibility Toolkit, falls die Praxis
   das ohnehin im Einsatz hat.
3. Jede Antwort gegen die „Ground Truth" der Praxis prüfen: Öffnungszeiten, Leistungen,
   Adresse, Spezialisierung, Ansprache — Abweichungen markieren.
4. Fehlerliste priorisieren: kritisch (falsche Öffnungszeiten/Adresse) vor kosmetisch
   (veraltete Leistungsbeschreibung).
5. Korrekturmaßnahmen ableiten — typischerweise Google-Business-Profil aktualisieren,
   Website-Textstellen schärfen, FAQ für häufig falsch beantwortete Fragen ergänzen.
6. Befund an die Praxis: was stimmt, was nicht, plus Korrekturvorschläge — ohne Zusage,
   wann oder ob sich die KI-Antwort dadurch ändert (darauf besteht kein direkter Einfluss).

**Aufwand:** ca. 2–3 Std. Erstcheck je Praxis, ca. 30 Min. bei Wiederholung.
**Tools:** ChatGPT (kostenlos) oder Semrush AI Visibility Toolkit, falls vorhanden.
**EU-Hosting-Frage entfällt** — es werden nur öffentliche Informationen verarbeitet, keine
Praxis- oder Patientendaten.
**Preis-Baustein:** noch nicht in `strategie-konzept.md` Kap. 6 zugeordnet — offener Punkt.

*Quelle: AInauten Use Case UC-034 „Die eigene Marke in AI-Suchergebnissen prüfen"
(https://usecases.ainauten.com/use-case/ai-suchpraesenz-pruefen/), als Ausgangsidee, nicht
1:1 übernommen.*

---

## UP-02 — Content-Aktualisierungs-Check (Sichtbarkeits-Pflege)

**Gehört zu:** Service-Katalog, Leistungsbereich *4 · Sichtbarkeit* — Ergänzung zur
„Auffindbarkeit in KI-Suchen (GEO)". **Keine** klassische SEO-Strategie/Linkbuilding; die
Abgrenzung in `service-katalog.md` („Was ich ausdrücklich NICHT anbiete") bleibt
unverändert — das hier ist Aktualitäts-Pflege, keine SEO-Strategie als Dienstleistung.

**Ziel:** Veraltete oder schwach performende Website-Inhalte der Praxis finden, damit sie
aktuell bleiben — relevant für Menschen und für KI-Suchsysteme gleichermaßen.

**Datenbasis:** Website-Inhalte (öffentlich) + Google-Search-Console-Export der Praxis
(Klicks/Impressionen je Seite) — keine Patientendaten.

**Ablauf:**
1. Voraussetzung prüfen: Hat die Praxis Google Search Console eingerichtet? Falls nein,
   zuerst einrichten (kurzer Zusatzschritt, kein eigenes Preis-Paket).
2. Search-Console-Export für einen Vergleichszeitraum ziehen (z. B. letzte 12 Monate je
   Seite: Klicks, Impressionen, Position).
3. Bestehende Seiteninhalte sammeln (URL + Veröffentlichungs-/letztes Änderungsdatum,
   soweit im CMS sichtbar).
4. Beides gegeneinander auswerten: Welche Seiten verlieren Sichtbarkeit, welche sind alt
   und nie aktualisiert, welche performen trotzdem gut (nicht anfassen)?
5. Prioritätsliste: Update lohnt sich (Verkehr vorhanden, Inhalt veraltet) vs. eher
   löschen/zusammenlegen (kein Verkehr, kein Mehrwert) vs. in Ruhe lassen.
6. Für die Top-Kandidaten konkrete Update-Vorschläge formulieren — nicht selbst umsetzen,
   außer gesondert vereinbart; Freigabe durch die Praxis vor jeder Änderung.

**Aufwand:** ca. 3–4 Std. je Praxis (abhängig von Seitenzahl), danach halbjährlich ca.
1–2 Std. als Wiederholung.
**Tools:** Claude (bzw. Claude Cowork bei Dateizugriff), Google Search Console — Zugriff
muss die Praxis selbst bereitstellen.
**Preis-Baustein:** noch nicht zugeordnet — offener Punkt.

*Quelle: AInauten Use Case UC-022 „Veraltete SEO-Artikel finden"
(https://usecases.ainauten.com/use-case/seo-inhalte-aktualisierung-auswaehlen/), als
Ausgangsidee.*

---

*Noch offen (nicht Teil dieser beiden Pläne): Preis-Zuordnung in `strategie-konzept.md`
Kap. 6, und ob UP-02 einen eigenen kurzen Verweis-Satz in `service-katalog.md` bekommt oder
unter dem bestehenden GEO-Punkt mitläuft.*
