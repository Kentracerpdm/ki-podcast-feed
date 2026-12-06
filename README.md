# Podcasts von Claude

Zwei automatische Podcasts, recherchiert und geschrieben von Claude, vertont mit einer Computerstimme.

| Podcast | Erscheint | Feed (in jeder Podcast-App „Per URL hinzufügen“) |
| --- | --- | --- |
| **KI-Update zum Mitnehmen** – die wichtigsten KI-News | Mo + Do | `https://raw.githubusercontent.com/Kentracerpdm/ki-podcast-feed/main/feed.xml` |
| **Tech-Radar Deutschland** – Tech-News aus Deutschland | Di + Fr | `https://raw.githubusercontent.com/Kentracerpdm/ki-podcast-feed/main/tech-de/feed.xml` |

## Aufbau
- `shows.json` – die Podcasts (Ordner, Titel, Stimmen)
- KI-Update liegt im Hauptordner, Tech-Radar in `tech-de/`. Je Podcast: `episodes/` (Sprechtexte), `quellen/`, `cover.jpg`, `ANLEITUNG-FOLGE.md`, `feed.xml`
- `tools/build_episodes.py` – macht aus neuen Texten MP3s (als Release hochgeladen) und schreibt die Feeds
- `.github/workflows/podcast.yml` – startet das automatisch bei jedem neuen Text

Der Quellcode wird gepflegt im (privaten) Repo KIProjecte, Ordner `ki-podcast/`.
