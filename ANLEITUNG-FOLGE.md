# So entsteht eine Folge

Diese Anleitung befolgt Claude bei jedem geplanten Lauf (Montag und Donnerstag früh).

## 1. Zeitraum klären
- Ist die neueste Folge in `episodes/` jünger als 2 Tage, **keine** neue Folge machen und den Lauf beenden.
- Das Datum der letzten Folge steht im neuesten Dateinamen in `episodes/`. Abgedeckt wird alles seit dieser Folge, sonst die letzten 4 Tage.
- Die letzten zwei Folgen kurz lesen, damit nichts doppelt erzählt wird. Gibt es zu einem alten Thema etwas Neues, darf es als Fortsetzung kommen („Letztes Mal ging es um …, jetzt …“).

## 2. Recherche
- Breit suchen: neue Modelle und Produkte (OpenAI, Anthropic, Google, Meta, Mistral, xAI, chinesische Labore), Forschung, Politik und Regeln (EU AI Act, USA, Deutschland), Wirtschaft (Deals, Chips, Rechenzentren), KI im Alltag und in Deutschland.
- Mindestens 8–12 Suchen, wichtige Artikel ganz lesen. Nur Sachen, die wirklich im Zeitraum passiert sind; Datum prüfen.
- Gerüchte nur als Gerücht kennzeichnen. Zahlen nur, wenn sie aus einer Quelle stammen.

## 3. Auswahl
- 5–7 Themen, die wichtigsten zuerst. Lieber weniger und dafür verständlich.
- Mischung: 1–2 große Nachrichten, ein paar mittlere, am Ende etwas Kurioses oder Alltägliches.

## 4. Sprechtext
- Länge: **1.300–1.500 Wörter** (ergibt etwa 10 Minuten).
- Ton: locker, wie ein gut gelaunter Kumpel, der sich auskennt. Duzen. Kurze Sätze. Kein Fachchinesisch – Begriffe kurz erklären.
- Ablauf: kurzes Hallo mit Datum und Überblick („Heute: …“) → Themen mit flüssigen Übergängen → zum Schluss „Mein Highlight der Woche“ in zwei, drei Sätzen → Verabschiedung („Bis Donnerstag“ bzw. „Bis Montag“).
- Es wird vorgelesen: keine Listen, keine Überschriften, keine Links, keine Klammern, keine Emojis. Abkürzungen ausschreiben, wenn man sie nicht spricht (z. B. „zum Beispiel“ statt „z. B.“). Zahlen so schreiben, wie man sie sagt („rund zwei Milliarden Dollar“).
- Fremdwörter, die man englisch ausspricht, sind okay (Chatbot, Open Source).
- Eigene Meinung höchstens leicht und als solche erkennbar; politisch neutral.

## 5. Datei
- `episodes/JJJJ-MM-TT.md` (Datum des Laufs), Aufbau:

```
---
title: KI-Update vom 7. Dezember: <das Hauptthema in wenigen Wörtern>
description: <ein Satz, der die 3 wichtigsten Themen nennt>
---
<Sprechtext>
```

- Darunter **nicht** in die Datei: Quellen. Die Quellen kommen stattdessen in `quellen/JJJJ-MM-TT.md` als Liste mit Links (die liest niemand vor, aber man kann nachschauen).
- Commit-Nachricht: `Folge JJJJ-MM-TT`, direkt auf `main` pushen. Den Rest (MP3, Feed) macht GitHub Actions automatisch.
