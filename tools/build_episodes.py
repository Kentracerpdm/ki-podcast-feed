#!/usr/bin/env python3
"""Macht aus neuen Skripten in episodes/*.md eine MP3, laedt sie als Release hoch
und schreibt feed.xml neu.

Aufbau einer Folge (episodes/JJJJ-MM-TT.md):

    ---
    title: KI-Update vom 7. Dezember
    description: Kurz in einem Satz, worum es geht.
    ---
    Der Sprechtext ...

Aufruf:  python tools/build_episodes.py            (im Repo-Hauptordner)
         python tools/build_episodes.py --no-upload (nur lokal testen)
"""
import asyncio
import datetime as dt
import email.utils
import html
import json
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EPISODES = ROOT / "episodes"
OUT = ROOT / "out"
INDEX = ROOT / "episodes.json"
FEED = ROOT / "feed.xml"

REPO = os.environ.get("GITHUB_REPOSITORY", "Kentracerpdm/ki-podcast-feed")
BRANCH = os.environ.get("FEED_BRANCH", "main")
RAW = f"https://raw.githubusercontent.com/{REPO}/{BRANCH}"

PODCAST_TITLE = "KI-Update zum Mitnehmen"
PODCAST_DESC = ("Zweimal pro Woche die wichtigsten KI-News in rund zehn Minuten, "
                "locker erzählt. Automatisch recherchiert und geschrieben von Claude.")
VOICES = ["de-DE-FlorianMultilingualNeural", "de-DE-ConradNeural", "de-DE-KillianNeural"]
RATE = "+4%"


def parse(md: Path):
    raw = md.read_text(encoding="utf-8")
    meta, body = {}, raw
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n(.*)$", raw, re.S)
    if m:
        for line in m.group(1).splitlines():
            if ":" in line:
                k, v = line.split(":", 1)
                meta[k.strip().lower()] = v.strip()
        body = m.group(2)
    return meta, body


def speech_text(body: str) -> str:
    """Markdown-Reste entfernen, damit die Stimme keine Sternchen vorliest."""
    t = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", body)  # Links -> Text
    t = re.sub(r"https?://\S+", "", t)
    t = re.sub(r"^#+\s*", "", t, flags=re.M)
    t = re.sub(r"[*_`>]", "", t)
    t = re.sub(r"^\s*[-•]\s+", "", t, flags=re.M)
    t = re.sub(r"\n{3,}", "\n\n", t)
    return t.strip()


async def tts(text: str, target: Path):
    import edge_tts
    last = None
    for voice in VOICES:
        try:
            await edge_tts.Communicate(text, voice, rate=RATE).save(str(target))
            if target.exists() and target.stat().st_size > 10_000:
                print(f"  Stimme: {voice}")
                return
        except Exception as e:  # naechste Stimme probieren
            last = e
            print(f"  {voice} fehlgeschlagen: {e}")
    # Notfall: gTTS (klingt robotischer, aber besser als keine Folge)
    try:
        from gtts import gTTS
        gTTS(text, lang="de").save(str(target))
        print("  Stimme: gTTS (Notfall)")
        return
    except Exception as e:
        raise RuntimeError(f"Keine Sprachausgabe moeglich: {last} / {e}")


def duration(mp3: Path) -> int:
    from mutagen.mp3 import MP3
    return int(MP3(str(mp3)).info.length)


def upload(tag: str, mp3: Path, title: str) -> str:
    subprocess.run(["gh", "release", "create", tag, str(mp3), "--repo", REPO,
                    "--title", title, "--notes", f"Folge {title}"], check=True)
    return f"https://github.com/{REPO}/releases/download/{tag}/{mp3.name}"


def fmt_dur(s: int) -> str:
    return f"{s // 3600:02d}:{s % 3600 // 60:02d}:{s % 60:02d}"


def write_feed(items):
    now = email.utils.format_datetime(dt.datetime.now(dt.timezone.utc))
    e = html.escape
    parts = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<rss version="2.0" xmlns:itunes="http://www.itunes.com/dtds/podcast-1.0.dtd" '
        'xmlns:atom="http://www.w3.org/2005/Atom">',
        "<channel>",
        f"<title>{e(PODCAST_TITLE)}</title>",
        f"<link>https://github.com/{REPO}</link>",
        f'<atom:link href="{RAW}/feed.xml" rel="self" type="application/rss+xml"/>',
        "<language>de-de</language>",
        f"<description>{e(PODCAST_DESC)}</description>",
        f"<itunes:summary>{e(PODCAST_DESC)}</itunes:summary>",
        "<itunes:author>Claude</itunes:author>",
        f'<itunes:image href="{RAW}/cover.jpg"/>',
        f"<image><url>{RAW}/cover.jpg</url><title>{e(PODCAST_TITLE)}</title>"
        f"<link>https://github.com/{REPO}</link></image>",
        '<itunes:category text="Technology"/>',
        "<itunes:explicit>false</itunes:explicit>",
        f"<lastBuildDate>{now}</lastBuildDate>",
    ]
    for it in sorted(items, key=lambda x: x["date"], reverse=True):
        pub = email.utils.format_datetime(
            dt.datetime.fromisoformat(it["date"]).replace(hour=6, tzinfo=dt.timezone.utc))
        parts += [
            "<item>",
            f"<title>{e(it['title'])}</title>",
            f"<description>{e(it['description'])}</description>",
            f"<itunes:summary>{e(it['description'])}</itunes:summary>",
            f'<enclosure url="{e(it["url"])}" length="{it["bytes"]}" type="audio/mpeg"/>',
            f'<guid isPermaLink="false">{e(it["guid"])}</guid>',
            f"<pubDate>{pub}</pubDate>",
            f"<itunes:duration>{fmt_dur(it['seconds'])}</itunes:duration>",
            "</item>",
        ]
    parts += ["</channel>", "</rss>", ""]
    FEED.write_text("\n".join(parts), encoding="utf-8")


def main():
    upload_on = "--no-upload" not in sys.argv
    items = json.loads(INDEX.read_text(encoding="utf-8")) if INDEX.exists() else []
    done = {it["date"] for it in items}
    OUT.mkdir(exist_ok=True)
    new = 0
    for md in sorted(EPISODES.glob("*.md")):
        date = md.stem
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", date) or date in done:
            continue
        meta, body = parse(md)
        title = meta.get("title") or f"KI-Update vom {date}"
        desc = meta.get("description") or title
        print(f"Neue Folge: {date} – {title}")
        mp3 = OUT / f"ki-update-{date}.mp3"
        asyncio.run(tts(speech_text(body), mp3))
        tag = f"folge-{date}"
        url = upload(tag, mp3, title) if upload_on else f"file://{mp3}"
        items.append({"date": date, "title": title, "description": desc, "url": url,
                      "bytes": mp3.stat().st_size, "seconds": duration(mp3), "guid": tag})
        new += 1
    INDEX.write_text(json.dumps(items, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    write_feed(items)
    print(f"{new} neue Folge(n), {len(items)} insgesamt.")


if __name__ == "__main__":
    main()
