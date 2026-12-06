# So entsteht eine Folge „Tech-Radar Deutschland“

Diese Anleitung befolgt Claude bei jedem geplanten Lauf (Dienstag und Freitag früh). Alle Pfade hier beziehen sich auf den Ordner `tech-de/`.

## 1. Zeitraum klären
- Ist die neueste Folge in `tech-de/episodes/` jünger als 2 Tage, **keine** neue Folge machen und den Lauf beenden.
- Abgedeckt wird alles seit der letzten Folge, sonst die letzten 4 Tage.
- Die letzten zwei Folgen kurz lesen, damit nichts doppelt erzählt wird. Gibt es zu einem alten Thema etwas Neues, darf es als Fortsetzung kommen.

## 2. Schwerpunkt: Tech aus und für Deutschland
- Digitalisierung von Staat und Alltag: Digitalministerium, Behörden-Apps, E-Akte, digitale Identität, Gesundheit (ePA, E-Rezept), Deutsche Bahn digital.
- Netze und Infrastruktur: Glasfaser, 5G/Mobilfunk, Telekom, Vodafone, O2, 1&1, Rechenzentren, Strom für Rechenzentren.
- Firmen und Wirtschaft: SAP, Siemens, Infineon, Bosch, Zalando, Delivery Hero, Chipfabriken (z. B. Dresden), Jobabbau oder Ausbau durch Technik.
- Startups und Geld: Finanzierungsrunden, Gründungen, Pleiten, Übernahmen (z. B. Aleph Alpha, Helsing, Black Forest Labs, N26, Trade Republic, Celonis).
- Regeln und Verbraucher: Datenschutz, Urteile, Verbraucherzentralen, Bundesnetzagentur, BSI-Warnungen, Preise und Tarife.
- Auch EU-Themen, wenn sie Deutschland direkt treffen.
- Gaming, Gadgets und Mobilität aus Deutschland, wenn es eine echte Nachricht ist.
- **KI nur, wenn es ein deutscher Bezug ist.** Reine KI-News aus den USA laufen im anderen Podcast „KI-Update zum Mitnehmen“.

## 3. Recherche
- Deutsche Quellen bevorzugen: heise online, golem.de, t3n, Handelsblatt, netzpolitik.org, tagesschau.de, Spiegel Netzwelt, Gründerszene, Computerbase, Pressemitteilungen von Firmen und Behörden.
- Mindestens 8–12 Suchen, wichtige Artikel ganz lesen. Nur Sachen, die wirklich im Zeitraum passiert sind; Datum prüfen.
- Gerüchte nur als Gerücht kennzeichnen. Zahlen nur, wenn sie aus einer Quelle stammen.

## 4. Auswahl
- 5–7 Themen, die wichtigsten zuerst. Lieber weniger und dafür verständlich.
- Mischung: 1–2 große Nachrichten, ein paar mittlere, mindestens ein Thema „Was heißt das für mich?“ (Verbraucher, Alltag), am Ende etwas Kurioses.

## 5. Sprechtext
- Länge: **1.300–1.500 Wörter** (ergibt etwa 10 Minuten).
- Ton: locker, wie eine gut gelaunte Freundin, die sich auskennt. Duzen. Kurze Sätze. Kein Fachchinesisch – Begriffe kurz erklären.
- Ablauf: kurzes Hallo („Willkommen beim Tech-Radar Deutschland“) mit Datum und Überblick → Themen mit flüssigen Übergängen → zum Schluss „Mein Radar-Fund der Woche“ in zwei, drei Sätzen → Verabschiedung („Bis Freitag“ bzw. „Bis Dienstag“).
- Es wird vorgelesen: keine Listen, keine Überschriften, keine Links, keine Klammern, keine Emojis. Abkürzungen ausschreiben, wenn man sie nicht spricht. Zahlen so schreiben, wie man sie sagt.
- Eigene Meinung höchstens leicht und als solche erkennbar; politisch neutral.

## 6. Datei
- `tech-de/episodes/JJJJ-MM-TT.md` (Datum des Laufs), Aufbau:

```
---
title: Tech-Radar vom 8. Dezember: <das Hauptthema in wenigen Wörtern>
description: <ein Satz, der die 3 wichtigsten Themen nennt>
---
<Sprechtext>
```

- Quellen kommen in `tech-de/quellen/JJJJ-MM-TT.md` als Liste: `- [Titel (Seite)](Link) – worum es ging`.
- Commit-Nachricht: `Tech-Radar JJJJ-MM-TT`, direkt auf `main` pushen. Den Rest (MP3, Feed) macht GitHub Actions automatisch.
