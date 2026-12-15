#!/usr/bin/env python3
"""Coleta notícias recentes dos feeds RSS da The Hacker News e SecurityWeek."""

from __future__ import annotations

import argparse
import html
import json
import re
import sys
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta, timezone
from email.utils import parsedate_to_datetime
from pathlib import Path

FEEDS = [
    ("The Hacker News", "https://feeds.feedburner.com/TheHackersNews"),
    ("SecurityWeek", "https://www.securityweek.com/feed/"),
]

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
        "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
    ),
    "Accept": "application/rss+xml, application/xml, text/xml;q=0.9, */*;q=0.8",
}

IGNORED_TITLE_PATTERNS = (
    r"^sponsored\b",
    r"\bwebinar\b",
    r"\bpodcast\b",
    r"^people on the move\b",
    r"virtual event lineup",
    r"summit\s+202\d",
)

STATE_FILE = Path(__file__).resolve().parent.parent / ".feed_state.json"


def strip_html(raw: str) -> str:
    text = html.unescape(raw or "")
    text = re.sub(r"<[^>]+>", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def parse_pub_date(raw: str) -> datetime | None:
    if not raw:
        return None
    try:
        dt = parsedate_to_datetime(raw.strip())
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=timezone.utc)
        return dt.astimezone(timezone.utc)
    except Exception:
        try:
            dt = datetime.fromisoformat(raw.strip().replace("Z", "+00:00"))
            if dt.tzinfo is None:
                dt = dt.replace(tzinfo=timezone.utc)
            return dt.astimezone(timezone.utc)
        except Exception:
            return None


def is_ignored(title: str) -> bool:
    lowered = title.strip().lower()
    return any(re.search(pat, lowered) for pat in IGNORED_TITLE_PATTERNS)


def fetch_xml(url: str, timeout: int = 20) -> bytes:
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read()


def parse_rss_items(source: str, xml_bytes: bytes) -> list[dict]:
    root = ET.fromstring(xml_bytes)
    items: list[dict] = []

    for item in root.findall(".//item"):
        title = strip_html(item.findtext("title") or "")
        link = (item.findtext("link") or "").strip()
        pub_raw = (item.findtext("pubDate") or "").strip()
        desc = strip_html(item.findtext("description") or "")
        if not title or not link:
            continue
        dt = parse_pub_date(pub_raw)
        items.append(
            {
                "source": source,
                "title": title,
                "url": link,
                "published_utc": dt.isoformat() if dt else pub_raw,
                "published_dt": dt,
                "summary": desc[:400] + ("..." if len(desc) > 400 else ""),
            }
        )

    return items


def load_state() -> dict:
    if not STATE_FILE.exists():
        return {"seen_urls": [], "last_success_at": None}
    try:
        data = json.loads(STATE_FILE.read_text(encoding="utf-8"))
        return {
            "seen_urls": list(data.get("seen_urls", [])),
            "last_success_at": data.get("last_success_at"),
        }
    except Exception:
        return {"seen_urls": [], "last_success_at": None}


def save_state(seen_urls: set[str], last_success_at: str | None = None) -> None:
    trimmed = sorted(seen_urls)[-500:]
    STATE_FILE.write_text(
        json.dumps(
            {
                "updated_at": datetime.now(timezone.utc).isoformat(),
                "last_success_at": last_success_at,
                "seen_urls": trimmed,
            },
            indent=2,
            ensure_ascii=False,
        )
        + "\n",
        encoding="utf-8",
    )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--hours",
        type=int,
        default=36,
        help="Janela máxima em horas para notícias (padrão: 36).",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Não atualiza .feed_state.json com as URLs retornadas.",
    )
    parser.add_argument(
        "--ignore-state",
        action="store_true",
        help="Ignora .feed_state.json e lista todos os itens dentro da janela.",
    )
    parser.add_argument(
        "--format",
        choices=("markdown", "json"),
        default="markdown",
        help="Formato de saída (padrão: markdown).",
    )
    parser.add_argument(
        "--skip-if-recent-hours",
        type=float,
        default=0,
        help="Se > 0, encerra sem coletar caso a última execução bem-sucedida tenha ocorrido há menos de N horas (útil para retentativa).",
    )
    parser.add_argument(
        "--mark-success",
        action="store_true",
        help="Apenas registra o timestamp atual como última execução bem-sucedida.",
    )
    args = parser.parse_args()

    state = load_state()
    seen_urls = set() if args.ignore_state else set(state["seen_urls"])
    last_success_raw = state.get("last_success_at")

    if args.mark_success:
        save_state(seen_urls, datetime.now(timezone.utc).isoformat())
        print("Execução registrada como concluída com sucesso.")
        return 0

    if args.skip_if_recent_hours > 0 and last_success_raw:
        last_dt = parse_pub_date(last_success_raw)
        if last_dt is not None:
            elapsed = (datetime.now(timezone.utc) - last_dt).total_seconds() / 3600.0
            if elapsed < args.skip_if_recent_hours:
                print(
                    f"SKIP: última curadoria bem-sucedida há {elapsed:.1f}h "
                    f"(< {args.skip_if_recent_hours}h). Nenhuma retentativa necessária."
                )
                return 0

    cutoff = datetime.now(timezone.utc) - timedelta(hours=args.hours)
    collected: list[dict] = []
    errors: list[str] = []

    for source, url in FEEDS:
        try:
            raw = fetch_xml(url)
            for item in parse_rss_items(source, raw):
                if is_ignored(item["title"]):
                    continue
                if item["url"] in seen_urls:
                    continue
                dt = item["published_dt"]
                if dt is not None and dt < cutoff:
                    continue
                collected.append(item)
        except (urllib.error.URLError, ET.ParseError, TimeoutError) as exc:
            errors.append(f"{source} ({url}): {exc}")

    collected.sort(
        key=lambda x: x["published_dt"] or datetime.min.replace(tzinfo=timezone.utc),
        reverse=True,
    )

    if not args.dry_run and collected:
        seen_urls.update(item["url"] for item in collected)
        save_state(seen_urls, last_success_raw)

    if args.format == "json":
        payload = {
            "count": len(collected),
            "errors": errors,
            "items": [
                {k: v for k, v in item.items() if k != "published_dt"}
                for item in collected
            ],
        }
        print(json.dumps(payload, indent=2, ensure_ascii=False))
    else:
        print(f"# Notícias novas nos feeds RSS ({len(collected)} itens)\n")
        for item in collected:
            dt_str = (
                item["published_dt"].astimezone().strftime("%Y-%m-%d %H:%M")
                if item["published_dt"]
                else item["published_utc"]
            )
            print(f"- **[{item['source']}]** ({dt_str}) [{item['title']}]({item['url']})")
            if item["summary"]:
                print(f"  - {item['summary']}")
        if errors:
            print("\n## Erros de coleta")
            for err in errors:
                print(f"- {err}")

    return 0 if collected or not errors else 1


if __name__ == "__main__":
    sys.exit(main())
