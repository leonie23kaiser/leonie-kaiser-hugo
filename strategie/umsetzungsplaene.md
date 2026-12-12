# Umsetzungspläne pro Leistung

*Ergänzung zu `service-katalog.md`: dort steht WAS angeboten wird, hier das WIE —
Schritt für Schritt, mit welchen Tools, welcher Aufwand. Wird laufend ergänzt, sobald eine
Leistung konkret durchdacht ist. Stand: 2026-12-12.*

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
