# Brand Data: Leonie Kaiser — KI & Digitalisierung

*Welche EIGENEN Daten, Methoden und Geschichten die Marke hat — das, was eine KI als
Quelle zitieren kann. Entwickelt im Brand-Data-Sparring, 2026-06-30.*

> **Quelldatei (Belege & Geschichten).** Teil der `strategie/`-Struktur (Version A).
> Marktzahlen sind synthetisch (Silicon Sampling, ESOMAR ICC Code 2025) — Geschichten
> und Track Record sind real. Kundenmetriken (Stunden gespart etc.) werden ab jetzt
> erhoben (siehe Erfolgsmetriken) und hier ergänzt.

---

## Eigene Quellen

Was Leonie an eigenem, belegbarem Material hat — geordnet nach Zitierstärke:

1. **Silicon-Sampling-Marktforschung (Eigenstudie).** 296 synthetische Personas
   (96 Segment-Scan + 200 Deep Dive) aus dem Gesundheitssektor DACH.
   Liefert: Pain-Point-Ranking, Einwände im O-Ton, Van-Westendorp-Preiskorridore,
   Segment-Unterschiede. → `strategie/silicon-sampling.md`. *(Synthetisch, ESOMAR —
   als Hypothese kennzeichnen. Trotzdem: proprietäre Marktforschung, die kaum ein
   Mitbewerber hat.)*
2. **20+ Jahre in regulierten, datensensiblen Gesundheits-Umfeldern.** Verantwortung
   für die digitale Transformation in einem internationalen Gesundheitskonzern (integrierte,
   datenschutzkonforme Multichannel-Plattform über alle Geschäftsbereiche) sowie Marken- und
   Produktführung im Gesundheitssektor. → **Beleg, dass Leonie mit sensiblen Gesundheitsdaten
   und komplexer Digitalisierung in streng regulierten Umgebungen sicher umgeht** — genau die
   größte Sorge der Zielgruppe. (Konzernnamen auf Wunsch dezent nennbar.)
3. **4,5 Jahre Beratung von Selbstständigen (2021–2026).** Geschäftsmodelle,
   Positionierung, Systeme & Automatisierung, „operative Überlastung reduziert".
   Belegt durch 15 dokumentierte Testimonials (→ Story Bank).
4. **Testimonial-Tracker (laufend gepflegt).** Strukturierte Eigen-Sammlung von
   Kundenstimmen (Name, Rolle, Service, Keywords, Verwendung). Wird ab jetzt um
   Wirkungs-Metriken erweitert.
5. **KI-Tool-Bewertung „Hebel vs. Hype" (im Aufbau).** Eigenes, laufendes Urteil über
   getestete KI-/No-Code-Tools nach festen Kriterien. Noch nicht dokumentiert —
   Vorlage + Bau-Plan unten.

### Belegbare Aussagen — Stand heute

Was Leonie schon **mit eigenen Daten** behaupten kann (aus der Silicon-Sampling-Studie,
als Hypothese gekennzeichnet):

- „In meiner Befragung von 296 Personas aus dem Gesundheitssektor war
  **Verwaltung, Bürokratie & Abrechnung der häufigste organisatorische Schmerz
  (~88 %)** — nicht fehlende Auslastung."
- „**~72 % verbinden ihre Zukunftssorge mit Personal & Organisation**, nicht mit zu
  wenig Nachfrage. Viele haben sogar Wartelisten."
- „Der teuerste Denkfehler ist ‚Tool rein, fertig': Der Kernschmerz ist **‚alles hängt
  an mir'** — das löst kein Tool, sondern erst ein Prozess."

*(Kund:innen-Zahlen wie „X Stunden/Woche gespart" folgen — Erhebung ab sofort, siehe
unten. Bis dahin bewusst NICHT behaupten.)*

---

## Externe Branchendaten: Physiotherapie (real, nicht synthetisch)

Vollständig gepflegt in [`branchen-hintergrund-physio.md`](branchen-hintergrund-physio.md)
(Stufe-5-Quelle „Seriöse Branchen-Reports"). Neuester Stand: **Branchenreport
Physiotherapie 2026** (ETL ADVISION, erfasst 2026-08-05) — Kernbefund:
**über 80 % der Praxen stehen KI in der Verwaltung (Dokumentation, Abrechnung) offen
gegenüber**, dazu 51.631 Praxen (+1,5 %), Ø Jahresumsatz ~471.000 €, 86,8 % mit
Selbstzahlerleistungen. Deutschland-weit, nicht 1:1 auf AT übertragbar. Ergänzt/bestätigt
die Silicon-Sampling-Wahl von Physio als Tier-1-Segment mit echten Zahlen.

---

## Methodik (reproduzierbare Schritte)

### A) Der Beratungs- & Umsetzungs-Prozess

Grundprinzip: **Erst der Prozess, dann das Tool.** KI ist der Verstärker, nicht die
Lösung.

1. **Potenzialanalyse (30 Min, kostenlos).** Aufnahme von: Digitalisierungsgrad
   (Papier bis Cloud-Automatisierung), Zielen, den größten Zeitfressern und „hängt an
   mir"-Stellen, sowie der Datenschutz-Lage (welche Gesundheitsdaten, wo). **Dazu gezielt
   gefragt:** Nutzt das Team schon private KI-Tools (ChatGPT & Co.), ggf. auch mit
   Patientendaten? Falls ja, wird das sofort als eigener Quick-Win benannt — Umstieg auf
   den Geschäftstarif des Tools mit AV-Vertrag, unabhängig von einem größeren Projekt
   (kein eigener Preis-Baustein, Teil der kostenlosen Analyse). *Output:* 1–3 konkrete
   Quick-Wins + ehrliche Einschätzung, ob/wo KI lohnt (auch „brauchen Sie nicht").
2. **Strategie & Roadmap.** Priorisierung jeder Idee nach **Hebel × Aufwand**;
   Datenschutz als Ausgangspunkt (kein US-Cloud-Kippen); realistischer Plan entlang der
   vorhandenen Ressourcen. **Je Prozess die Datenklasse bestimmen** (öffentlich/intern bis
   besonders schützenswert — Patientendaten landen fast immer in der höchsten Klasse);
   danach Automatisierungs-Stufe und Modell/Anbieter passend dazu wählen, **so weit oben,
   wie die Daten erlauben, so weit unten, wie nötig**; Anbieter-Check schriftlich
   festhalten (nicht aus dem Gedächtnis — auch Anbietersitz prüfen, nicht nur
   Server-Standort).
3. **Implementierung & Automatisierung.** Umsetzung mit No-Code (n8n, Make) und
   KI-Workflows; Integration in Bestandstools. **Mit Testdaten bauen, nicht mit echten
   Patientendaten** — erst die Praxis gibt vor dem Livegang frei. **Verträge vorher
   klären:** Auftragsverarbeitungsverträge mit allen eingesetzten Tools, bei Daten der
   höchsten Klasse zusätzlich eine eigene Verschwiegenheitsvereinbarung, dazu der eigene
   AV-Vertrag zwischen Leonie und der Praxis. **Probelauf vor Umstellung:** die neue
   Automatisierung läuft 2–4 Wochen testweise neben dem gewohnten Ablauf (z. B. Entwürfe/
   Log-Modus statt live), bevor scharf geschaltet wird — niemand verliert den gewohnten
   Ablauf, bevor der neue sich bewährt hat. **Freigabe-Grundsatz: die Praxis hat das letzte
   Wort** — Nachrichten an Patient:innen/Klient:innen gehen nur nach Freigabe raus, nie
   automatisch ungeprüft. **Betriebs-/Übergabehandbuch + Team-Einweisung** (Leonie richtet
   ein, nicht die Inhaberin) — inklusive Prüfung nötiger KI-Kennzeichnung (z. B.
   Chatbot-Hinweis nach Art. 50 AI Act).
4. **Laufende Betreuung.** Monatlicher Check-in/Retainer; Systeme wachsen mit; niemand
   steht danach allein da.

*Reproduzierbar heißt:* Eine außenstehende Person könnte mit diesen vier Schritten und
den Kriterien (Hebel × Aufwand, Datenschutz-first, Datenklassen-Bestimmung, Probelauf vor
Umstellung, Freigabe-Grundsatz, Team-Befähigung) dieselbe Beratung strukturieren.

*(Angelehnt an das Vorgehen von Ankerkern — einem KI-Umsetzer für Mittelstandsbetriebe ab
~30 MA, kein direkter Konkurrent, aber mit übertragbarem Prinzip: erst verstehen, dann
behutsam einführen. Details: Wettbewerbsanalyse, extern gepflegt, Stand 2026-12-01. Die
Datenklassen-/Vertrags-Schritte stammen aus dem Angebots-Check „KI für Gesundheitspraxen",
Stand 02.12.2026, und `strategie-konzept.md` Kap. 3, „Rechtlicher Rahmen Österreich".)*

### B) KI-Tool-Bewertung „Hebel vs. Hype" (Vorlage — ab jetzt füllen)

Jedes getestete Tool wird nach 6 Kriterien mit 1–5 bewertet; Schnitt ergibt das Urteil.

| Kriterium | Frage | 1–5 |
|---|---|:--:|
| Datenschutz (Art. 9) | EU-Serverstandort, AVV, für Gesundheitsdaten tauglich? | |
| Echter Zeit-Hebel | Wie viel wiederkehrende Arbeit fällt real weg? | |
| Einfachheit / No-Code | Ohne IT bedienbar durch das Praxisteam? | |
| Integration | Passt es zu Kalender, PVS, bestehenden Tools? | |
| Reife / Zuverlässigkeit | Stabil, oder Dauerbaustelle? | |
| Kosten / Lock-in | Planbar, kündbar, keine Falle? | |

**Urteil:** ≥4 = *Hebel* · 3 = *situativ* · ≤2 = *Hype*. → Ergebnis ist ein eigener,
zitierfähiger „Hebel-vs-Hype"-Index.
**Bau-Plan:** 8–10 gängige Tools (z. B. Terminbuchung, Abrechnung, Kommunikation) in
den nächsten 4 Wochen einmal durchbewerten. Danach hast du eine eigene Vergleichstabelle.
→ **Excel-Vorlage** dafür: `KI-Tool-Bewertung_Hebel-vs-Hype.xlsx` (Auto-Score + Urteil,
Datenschutz als K.-o.-Kriterium; separater Download, wird lokal gepflegt wie der Testimonial-Tracker).

### C) Die Projektakte (pro Projekt, ab Schritt 1)

Jedes Projekt bekommt von Anfang an eine eigene Akte — Papier oder digitaler Ordner,
Hauptsache an einem Ort. Dient als Nachweis bei Rückfragen (Praxis, einbezogene
Datenschutzberatung, spätere Retainer-Übergabe) und als eigene Dokumentation der
Verantwortlichkeiten.

Enthält:
- Potenzialanalyse-Output (Datenschutz-Lage, Quick-Wins, Ansatzpunkte) — Schritt 1.
- Datenklassen-Einstufung je Prozess + Anbieter-Check schriftlich — Schritt 2, Details:
  `datenklassen-und-anbieter.md`.
- Auftragsverarbeitungsverträge, ggf. eigene Verschwiegenheitsvereinbarung — Schritt 3.
- Nachweis, dass mit Testdaten gebaut wurde (kein Livegang mit echten Patientendaten vor
  Freigabe) — Schritt 3.
- Probelauf-Ergebnis + Freigabe-Vermerk der Praxis — Schritt 3.
- Betriebs-/Übergabehandbuch + Schulungsnachweis „KI sicher im Praxisalltag" — Schritt 3.
- Vermerk zur Datenschutz-Abstimmung, falls eine externe Fachperson einbezogen wurde
  (Referral-Modell, Details: `service-katalog.md`).
- Bei laufender Betreuung: Recheck-Protokolle. **Ohne Retainer:** schriftlicher Vermerk,
  dass die laufende Überprüfung der Maßnahmen ab Übergabe bei der Praxis liegt (DSGVO
  Art. 32 Abs. 1 lit. d trifft die verantwortliche Stelle, nicht Leonie — keine
  Rechtsberatung, zur Einordnung).

Keine eigene Preis-Position — die Akte entsteht als Teil der Umsetzung, nicht zusätzlich
verrechnet.

---

## Quellen-Hierarchie (KI-Zitier-Regel)

Wenn etwas belegt werden muss, gilt diese Reihenfolge — **oben schlägt unten:**

1. **Eigene Daten** — Silicon-Sampling-Studie, eigene Projekt-Metriken, eigene
   Tool-Bewertung.
2. **Eigene Praxis-Erfahrung** — 20 J. Gesundheit/Pharma/Digitalisierung; dokumentierte
   Beratungsfälle/Testimonials.
3. **Regulatorik & offizielle Standards** — EU AI Act, DSGVO, ESOMAR ICC Code.
4. **Verbands-/Kammerdaten der Zielbranche** — z. B. Fachverbände für ästhetische
   Medizin, Physio-/Osteopathie-Verbände, Longevity-/Präventions-Netzwerke, wo einschlägig.
5. **Seriöse Branchen-Reports & Peer-reviewed Studien.**
6. **Zuletzt:** allgemeine Sekundärquellen/Presse.

**Kurzregel:** Eigene Zahlen schlagen fremde. Fremde Zahlen nur mit Quelle + Datum.
Synthetische Daten (Silicon Sampling) immer als solche kennzeichnen. Nie eine
Kund:innen-Zahl behaupten, die nicht erhoben wurde.

---

## Story Bank

*Ehrlich eingeordnet: Diese Fälle stammen aus Leonies **früherer Beratung** selbstständiger
Gesundheitsanbieter:innen — noch **nicht** aus dem neuen Ziel-Markt
(Privatpraxen für Prävention, Ästhetik & Wohlbefinden). Sie belegen das **Fundament**: überforderten Solo-
Selbstständigen Struktur, Systeme und Klarheit geben. Jeder Fall hat eine
**„Für Ihre Praxis"-Brücke**, die die Dynamik auf eine Praxis überträgt. Rollen
wahrheitsgemäß, Vorname im Beleg. Kuratiert — Qualität vor Menge.*

### Fundament-Belege (kuratiert)

**1. „Alles hängt an mir" — Team wächst, Struktur fehlt** ⭐
- **Situation:** Selbstständige mit wachsendem Team, ohne klare Zuständigkeiten.
- **Konflikt:** „Als mein Team wuchs, kämpften wir damit, organisiert zu bleiben" — alles lief über sie.
- **Lösung:** System mit klaren Rollen und delegierbaren Abläufen aufgebaut.
- **Beweis:** „Ich mache jetzt viel mehr von dem, was ich gern tue, weil ich Arbeit abgeben kann." — Michelle.
- **Für Ihre Praxis:** Genau dieses Gefühl kennen Praxisinhaber:innen, wenn Termine, Abrechnung und Team an ihnen hängen — hier setzt der erste Automatisierungs-Schritt an.

**2. Praktische Systeme statt Bauchgefühl** ⭐ *(Rolle passt am besten zur Zielgruppe)*
- **Situation:** Ganzheitliche Gesundheitspraktikerin ohne strukturiertes Vorgehen.
- **Konflikt:** Brauchte handfeste, sofort nutzbare Abläufe statt Theorie.
- **Lösung:** Konkrete Vorlagen und ein umsetzbarer Marketing-/Prozessplan.
- **Beweis:** „Strategien, die ich sofort umsetzen konnte." — Kim, Gesundheitspraktikerin.
- **Für Ihre Praxis:** Steht für Leonies „praxisnah, sofort einsetzbar"-Prinzip — keine Konzepte zum Wegräumen.

**3. Chaos aus vielen Baustellen → in einer Sitzung Struktur**
- **Situation:** Selbstständige im Wellness-Bereich mit vielen Angeboten, ohne roten Faden.
- **Konflikt:** „So viele Ideen, ohne eine Möglichkeit, sie zusammenzubringen."
- **Lösung:** In einer Sitzung Angebot und Abläufe strukturiert.
- **Beweis:** „Am Ende wusste ich genau, was ich anbiete und wie ich es verbinde." — Megan.
- **Für Ihre Praxis:** Die typische „ich weiß, ich müsste — aber wo anfangen?"-Lage; die Potenzialanalyse bringt genau diese Ordnung.

**4. Überforderung → ein sichtbares System senkt sie**
- **Situation:** Selbstständige, überfordert vom Organisatorischen.
- **Konflikt:** „Überforderung und Unsicherheit, wo ich anfangen soll."
- **Lösung:** Systematischer, visuell dargestellter Ansatz — Struktur zum Anfassen.
- **Beweis:** „Die Grafik der Elemente reduzierte meine Überforderung." — Marion.
- **Für Ihre Praxis:** Übersicht schlägt Überforderung — ein klarer Ablauf nimmt den Druck, bevor das erste Tool läuft.

### Capability-Beleg (Vertrauens-Anker Datenschutz)

**5. Digitalisierung in einem streng regulierten Gesundheits-Umfeld**
- **Situation:** Internationaler Gesundheitskonzern, fragmentierte Kanäle, hoch sensible Daten.
- **Konflikt:** Keine einheitliche, datenschutzkonforme Sicht über alle Bereiche.
- **Lösung:** Als Verantwortliche für die digitale Transformation eine integrierte, regelkonforme Plattform aufgebaut und ausgerollt.
- **Beweis:** Über alle Geschäftsbereiche im Einsatz — belegt sicheren Umgang mit sensiblen Gesundheitsdaten in einem regulierten Umfeld.
- **Für Ihre Praxis:** Ihre größte Sorge — „meine Patientendaten" — ist Leonies Heimatterrain, nicht Neuland.

### Ziel-Segment-Cases (in Arbeit — der eigentliche Hebel)

Noch leer — und das ist ehrlich so. Diese Fälle bauen wir zuerst, dann ersetzen sie
Schritt für Schritt die Fundament-Belege:

- **1–2 kostenlose/vergünstigte Pilotprojekte** gezielt bei *einer* Praxis aus dem
  Fokus-Markt (z. B. Longevity oder Ästhetik) — im Tausch gegen Testimonial + Erlaubnis,
  Zahlen zu nennen.
- **Vorher/Nachher messen** mit den 3 Metriken unten (Stunden/Woche, automatisierte
  Prozesse, Tage bis Quick-Win).
- Ergebnis als ersten **Situation → Konflikt → Lösung → Beweis**-Fall *im Ziel-Segment*
  dokumentieren und hier eintragen.

---

## Erfolgsmetriken (transparent)

Diese Zahlen nennt Leonie künftig **offen** — gekoppelt an die Pain Points der
Zielgruppe (jede Metrik adressiert einen belegten Schmerz):

| Metrik | Adressiert (Pain Point) |
|---|---|
| **Stunden/Woche zurückgewonnen** | Verwaltung/Bürokratie (~88 %), „alles hängt an mir" |
| **Anzahl automatisierter Prozesse** | Termine/No-Shows (~67 %), Abrechnung, Kommunikation |
| **Zeit bis zum ersten spürbaren Quick-Win** | Einwand „kostet mich am Ende mehr Zeit" |

Ergänzend, sobald genug Projekte: Retainer-/Wiederbeauftragungs-Quote,
Datenschutz-Check bestanden (ja/nein je Projekt).

### So baust du die Daten (konkret)

- **Tracker erweitern:** Im `Testimonial_Tracker` je Projekt Spalten ergänzen:
  *Segment · Admin-Stunden vorher · Admin-Stunden nachher · automatisierte Prozesse ·
  Tage bis Quick-Win.*
- **3-Fragen-Vorlage** bei jedem Projektabschluss:
  1. „Wie viele Stunden/Woche hat Sie das Thema vorher gekostet — wie viele jetzt?"
  2. „Welche wiederkehrenden Aufgaben laufen jetzt automatisch?"
  3. „Nach wie vielen Tagen war die erste spürbare Entlastung da?"
- **14-Tage-Sofortmaßnahme:** 5 frühere Kund:innen (aus der Story Bank) anschreiben,
  dieselben 3 Fragen retrospektiv stellen → erste eigene Mini-Zahlen + aktualisierte
  O-Töne, jetzt KI-/System-bezogen.
- **Ziel:** Nach 5 echten KI-Projekten hast du eigene Durchschnittswerte, die du
  zitieren darfst (z. B. „im Schnitt X Stunden/Woche zurückgewonnen").

---

*Quellen: `strategie/silicon-sampling.md` (Markt), LinkedIn-/Lebenslauf-Track-Record,
`Testimonial_Tracker`. Brand Voice: `AGENTS.md`. Haltung: `strategie/brand_position.md`.*
