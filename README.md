# KI-Update zum Mitnehmen

Zweimal pro Woche (Montag und Donnerstag) die wichtigsten KI-News in rund zehn Minuten, locker erzählt. Recherche und Text: Claude. Stimme: Computerstimme.

**Feed zum Abonnieren** (in jeder Podcast-App „Per URL hinzufügen“):

```
https://raw.githubusercontent.com/Kentracerpdm/ki-podcast-feed/main/feed.xml
```

## Aufbau
- `episodes/` – die Sprechtexte, eine Datei pro Folge
- `quellen/` – die Quellen zu jeder Folge
- `tools/build_episodes.py` – macht aus neuen Texten MP3s (als Release hochgeladen) und schreibt `feed.xml`
- `.github/workflows/podcast.yml` – startet das automatisch bei jedem neuen Text
- `ANLEITUNG-FOLGE.md` – wie eine Folge geschrieben wird

Der Quellcode wird gepflegt im (privaten) Repo KIProjecte, Ordner `ki-podcast/`.
