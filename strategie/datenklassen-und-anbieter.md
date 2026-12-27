# Datenklassen, Betriebsstufen & Architektur-Muster

*Referenz-Dokument zu `brand_data.md` Methodik Schritt 2 („Strategie & Roadmap") und
`strategie-konzept.md` Kap. 3 („Rechtlicher Rahmen Österreich"). Quelle: Umsetzungsleitfaden
Track A Gesundheitspraxen + Klärung vom 12.12.2026, **korrigiert und mit Beispielen ergänzt
am 18.12.2026 anhand der offiziellen Kursunterlagen** (`ki-consultant-lehrgang`, Termin 13:
„Entscheidungshilfe — Wo darf die KI laufen?", „Anbieter-Check für KI-Dienste",
„n8n-Workflow Pseudonymisierung vor dem Modell", Stand 18.11.2026). Keine Rechtsberatung.*

## Drei unabhängige Achsen

Datenklasse, Anbieter und technisches Muster werden oft in einem Atemzug gedacht — das sind
aber **drei getrennte Entscheidungen**, die je Prozess einzeln getroffen werden:

1. **Datenklasse** — was für Daten sind das.
2. **Betriebsstufe / Anbieter** — wer verarbeitet die Daten, unter welchen vertraglichen
   und technischen Bedingungen.
3. **Architektur-Muster** — wie der Datenfluss technisch aussieht.

## 1 · Datenklassen (mit Erkennungsfrage, Original-Wortlaut Kursunterlage)

| Klasse | Erkennungsfrage | Beispiel aus deinem Angebot |
|---|---|---|
| 1 — öffentlich | Steht es schon auf der Website? | Website-Texte, FAQ, allgemeine Praxis-Infos |
| 2 — intern | Würde es der Konkurrenz helfen, aber niemandem schaden? | interne Abläufe, Praxis-Handbuch-Struktur (ohne Patientenbezug) |
| 3 — personenbezogen | Lässt sich ein Mensch erkennen? | Name, Kontakt, reine Terminhistorie ohne Behandlungsinhalt |
| 4 — besonders schützenswert | Gesundheit, Berufsgeheimnis, Kronjuwelen? | Behandlungsnotizen, Befunde, alles mit Diagnose-/Therapiebezug — bei Praxen der Normalfall, sobald Behandlung draufsteht |

## 2 · Betriebsstufen (wer/wo verarbeitet, Original-Wortlaut Kursunterlage)

| Stufe | Was es ist | Rechtliche Mindestausstattung | Beispiel |
|---|---|---|---|
| 1 | Verbraucher-Abo (ChatGPT/Claude/Gemini privat) | nur öffentliche Daten | eigene private Recherche, nie mit Praxisdaten |
| 2 | Geschäftstarif/API (Team, Business, Enterprise) | AV-Vertrag, Opt-out Training, DPF-Liste geprüft | Claude/ChatGPT Business-Tarif für Textentwürfe ohne Gesundheitsdaten |
| 3 | Hyperscaler mit EU-Region (Bedrock, Vertex, Azure mit EU-Endpunkt) | wie Stufe 2, plus EU-Profil/regionaler Endpunkt | Claude über AWS Bedrock mit EU-Inferenzprofil |
| 4 | Europäischer Anbieter (Plattform/Cloud mit EU-Sitz) | AV-Vertrag, Unterauftragnehmer bis zum Modell geprüft | **Langdock** — in der aktuellen Kurs-Tool-Übersicht (Stand 01.12.2026) als „Kernwerkzeug" geführt: „DSGVO-konforme Plattform mit mehreren Modellen und Agenten für Teams … gute Empfehlung für Praxen mit Team; deutscher AVV." Das ist eine stärkere Absicherung als eine reine Web-Recherche — trotzdem vor dem ersten Kundenprojekt die aktuellen Vertragsunterlagen/Preise direkt bei Langdock gegenprüfen (Anbieter-Check unten), weil sich Konditionen ändern können. |
| 5 | Eigener Betrieb (offene Modelle im Haus oder beim EU-Hoster) | TOM, Zugang abgesichert, Updates eingeplant | Ollama lokal, falls eine Praxis gar nichts nach außen geben will |

**Merksatz aus dem Kurs:** So weit oben auf der Leiter, wie die Daten es erlauben. So weit
unten, wie nötig.

## 3 · Architektur-Muster (wie der Datenfluss technisch aussieht)

| Muster | Beschreibung | Rolle von n8n/Langdock |
|---|---|---|
| A — direkt in der Cloud | Daten gehen direkt an den Modell-Anbieter | — |
| B — Schutzschicht/Pseudonymisierung | Daten werden vor dem Absenden entschärft (Namen/Identifikatoren ersetzt) | Pseudonymisierung ist eine **Technik**, kein eigenes Tool |
| C — Gateway/Hybrid | ein Orchestrierungs-Layer entscheidet, routet, protokolliert, kann Pseudonymisierung als einen Schritt enthalten | **n8n** übernimmt die Orchestrierungs-Rolle — No-Code-Workflow-Tool, keine KI-Plattform |
| D — alles im Haus | nichts verlässt die Praxis | lokale Installation, kein Cloud-Anbieter nötig |

**n8n und Langdock sind nicht austauschbar:** n8n orchestriert Abläufe (Muster C), Langdock
ist ein möglicher Stufe-4-**Anbieter**/Modell-Zugang. Sie lassen sich kombinieren — n8n ruft
bei Bedarf Langdock statt direkt Claude/OpenAI als Modell-Zugang auf.

### Konkretes Beispiel aus der Kursunterlage: der n8n-Workflow „Pseudonymisierung vor dem Modell"

Baustein für Baustein (Datei: `KIC12-T13-n8n-Pseudonymisierung.json`, direkt übertragbar auf
eine Patientenanfrage-Mail statt der Mandantenmail im Original):

1. **Mail kommt rein** (im eigenen n8n, läuft nicht in der Cloud).
2. **Pseudonymisieren** (eigenes System): ersetzt E-Mail, Telefon, Adresse, Namen etc. durch
   Platzhalter wie `[PERSON_1]`.
3. **Antwortentwurf mit Claude** (Cloud): sieht **nur** die Platzhalter, nie die echten Daten.
4. **Echte Daten wieder einsetzen** (eigenes System): tauscht die Platzhalter zurück.
5. **Mensch prüft vor Versand** — kein automatischer Versand.

**Grenze, wörtlich aus der Kursunterlage:** „Pseudonymisierte Daten bleiben personenbezogen,
solange die Zuordnung existiert. AV-Vertrag und Transferprüfung mit dem Modellanbieter
bleiben nötig, das Risiko sinkt aber deutlich." — Pseudonymisierung ersetzt also nie den
AV-Vertrag, senkt aber das Risiko erheblich und macht einen Stufe-2/3-Anbieter für mehr
Fälle vertretbar.

## Faustregel je Datenklasse (korrigierte Fassung, Original-Tabelle „Datenklasse bestimmen")

- **Klasse 3 (personenbezogen, keine Gesundheitsdaten):** Stufe 2 oder 3 + AV-Vertrag +
  Transferprüfung reicht; Pseudonymisierung ist ein zusätzliches Plus, kein Muss.
- **Klasse 4 (Gesundheitsdaten):** **Stufe 4 oder 5, ODER Stufe 3 mit Pseudonymisierung UND
  zusätzlicher Prüfung.** Pseudonymisierung allein (ohne die zusätzliche Prüfung) reicht
  nicht automatisch — aber in Kombination mit Prüfung ist Stufe 3 + Pseudonymisierung ein
  **zulässiger** Weg, nicht nur Stufe 4/5. (Das korrigiert eine zu enge Formulierung aus der
  vorherigen Fassung dieses Dokuments.)

### Konkretes Beispiel für deinen Fall: der E-Mail-Assistent

- **Reine Terminanfrage** ohne Behandlungsinhalt (Klasse 3) → Claude Business-Tarif
  (Stufe 2) + AV-Vertrag reicht, Pseudonymisierung optional.
- **Anfrage mit Behandlungsbezug** (z. B. „Wie geht es mir nach der letzten Behandlung
  weiter", Klasse 4) → zwei gangbare Wege: **(a)** Stufe 4 (Langdock oder vergleichbarer
  EU-Anbieter) **oder (b)** Stufe 2/3 (Claude API) + der n8n-Pseudonymisierungs-Workflow
  oben + Mensch prüft vor Versand + Vermerk in der Projektakte, dass die Pseudonymisierung
  geprüft wurde.

## Sonderfälle (Original-Tabelle, Auszug — relevant für Praxen)

| Wenn der Kunde … | Dann zusätzlich |
|---|---|
| Berufsgeheimnisträger ist | Verschwiegenheitsvereinbarung in Textform (§ 203 StGB u. Ä. — für Gesundheitsberufe in Österreich: § 121 StGB, § 36 MTD-Gesetz) |
| ein Hochrisiko-System betreibt | AI Act Art. 26: Aufsicht, Protokolle mindestens sechs Monate — **betrifft deine üblichen Praxis-Projekte in aller Regel nicht**, siehe Hinweis unten |

**Zu Art. 26 (Betriebsüberwachung) — Einordnung:** Diese verschärfte Pflicht gilt nur für
**Hochrisiko-Systeme nach Anhang III** (u. a. Beschäftigung/Personal, Bonität,
Strafverfolgung) — und davon **erst ab 02.12.2027**. Deine typischen Angebote (Termine,
E-Mail-Vorsortierung, Dokumentation, Nachsorge) fallen **nicht** darunter — dafür gelten nur
Art. 4 (KI-Kompetenz) und Art. 50 (Kennzeichnungspflicht). Wichtige Ausnahme, aus der
Kursunterlage wörtlich: Ein Chatbot, der „plötzlich zu Gesundheitsfragen beraten soll",
kippt in Hochrisiko-Nähe — genau deshalb gilt bereits die bestehende Regel „ohne
medizinische Auskunft" für den Chat-Assistenten (`service-katalog.md`). Solange diese
Grenze eingehalten wird, bleibt Art. 26 fern.

## Anbieter-Check (vor jedem neuen Tool/Vertrag)

Checkliste 1:1 aus der Kursunterlage nutzen (`ki-consultant-lehrgang`, Termin 13,
„Anbieter-Check für KI-Dienste") — Fragen zu Sitz & Zugriff, Speicher & Verarbeitung,
Vertrag & Datennutzung, Sicherheit, Ausstieg. Schriftlich stellen, Antworten in der
Projektakte ablegen.

## Vorgehen je Projekt

1. Datenklasse je Prozess bestimmen (Methodik Schritt 2).
2. Passende Betriebsstufe wählen — so weit oben wie die Daten erlauben, so weit unten wie
   nötig.
3. Architektur-Muster danach festlegen, nicht umgekehrt.
4. Anbieter-Check durchführen (siehe oben).
5. Alles schriftlich in der Projektakte festhalten (siehe `brand_data.md` Methodik,
   Abschnitt C).
