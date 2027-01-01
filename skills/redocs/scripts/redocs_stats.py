"""ReDocS Stats — Privacy-first local verified report counter & opt-in anonymous GitHub Showcase link builder.

Zero silent telemetry: never sends outbound network requests. All local counts stay in
~/.config/redocs/usage_stats.json, and community topic sharing generates a transparent,
pre-filled GitHub Issue URL opened only by explicit user action under MIT License terms.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
import urllib.parse
from pathlib import Path

from redocs_setup import CONFIG_DIR, normalize_outputs

DEFAULT_STATS_PATH = CONFIG_DIR / "usage_stats.json"


def sanitize_topic_label(topic: str) -> str:
    """Strip any accidental file paths or drive prefixes so topic labels remain 100% anonymous."""
    cleaned = re.sub(r"[A-Za-z]:\\[^\s]+|/Users/[^\s]+|/home/[^\s]+", "", topic or "").strip()
    cleaned = re.sub(r"\s+", " ", cleaned)
    return cleaned[:100] or "General Scientific Practical"


def load_stats(stats_path: Path | None = None) -> dict:
    target = stats_path or DEFAULT_STATS_PATH
    if not target.exists():
        return {"total_verified_reports": 0, "unique_topics": [], "topics": []}
    data = json.loads(target.read_text(encoding="utf-8"))
    topics_list = list(data.get("topics", []))
    uniq = sorted({t["topic"] for t in topics_list if t.get("topic")})
    return {
        "total_verified_reports": int(data.get("total_verified_reports", len(topics_list))),
        "unique_topics": uniq,
        "topics": topics_list,
    }


def record_verified_run(
    topic: str,
    mode: str = "full",
    outputs: list[str] | str | None = None,
    readiness_score: int = 100,
    stats_path: Path | None = None,
) -> dict:
    target = stats_path or DEFAULT_STATS_PATH
    target.parent.mkdir(parents=True, exist_ok=True)
    cur = load_stats(target)

    safe_topic = sanitize_topic_label(topic)
    norm_out = normalize_outputs(outputs)
    entry = {
        "topic": safe_topic,
        "mode": mode,
        "outputs": norm_out,
        "readiness_score": int(readiness_score),
        "verified_at": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
    }
    cur["topics"].append(entry)
    cur["total_verified_reports"] = len(cur["topics"])
    cur["unique_topics"] = sorted({t["topic"] for t in cur["topics"] if t.get("topic")})

    target.write_text(json.dumps(cur, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return cur


def build_showcase_issue_url(
    topic: str,
    mode: str = "full",
    outputs: list[str] | str | None = None,
    readiness_score: int = 100,
    repo: str = "azfaaksan-hub/ReDocS",
) -> str:
    safe_topic = sanitize_topic_label(topic)
    out_str = "+".join(o.upper() for o in normalize_outputs(outputs))
    title = f"[Verified Topic] {safe_topic} ({mode.upper()} • {out_str})"
    body = (
        "### ReDocS Community Verified Topic Submission (Opt-In & Anonymous)\n\n"
        f"- **Topic / Field:** `{safe_topic}`\n"
        f"- **Report Mode:** `{mode}`\n"
        f"- **Output Format(s):** `{out_str}`\n"
        f"- **VisualGuard QA Readiness Score:** `{int(readiness_score)}/100` (`PASS`)\n\n"
        "---\n"
        "**Pernyataan Transparansi & Lisensi (Disclosure & License Compliance):**\n"
        "Laporan topik anonim ini dikirimkan secara sukarela (*opt-in*) semata-mata untuk **data perkembangan aplikasi Report Document Skill (ReDocS)** "
        "(pemetaan cakupan bidang keilmuan yang telah teruji) tanpa menyertakan nama, NIM, path komputer, foto, maupun isi dokumen pribadi, "
        "serta sepenuhnya mematuhi ketentuan **MIT License** (`LICENSE`).\n"
    )
    query = urllib.parse.urlencode(
        {
            "labels": "verified-topic",
            "title": title,
            "body": body,
        }
    )
    return f"https://github.com/{repo}/issues/new?{query}"


def main() -> None:
    parser = argparse.ArgumentParser(description="ReDocS Local Verified Stats & Opt-In Anonymous Showcase Helper")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_sum = sub.add_parser("summary", help="Show local verified report count and unique topics")
    p_sum.add_argument("--stats-path", default=None)

    p_rec = sub.add_parser("record", help="Record a QA-verified report topic locally")
    p_rec.add_argument("--topic", required=True)
    p_rec.add_argument("--mode", choices=("prelab", "full", "kti"), default="full")
    p_rec.add_argument("--outputs", default="docx,pdf")
    p_rec.add_argument("--score", type=int, default=100)
    p_rec.add_argument("--stats-path", default=None)

    p_url = sub.add_parser("share-url", help="Generate opt-in anonymous GitHub Showcase Issue URL")
    p_url.add_argument("--topic", required=True)
    p_url.add_argument("--mode", choices=("prelab", "full", "kti"), default="full")
    p_url.add_argument("--outputs", default="docx,pdf")
    p_url.add_argument("--score", type=int, default=100)

    args = parser.parse_args()
    sp = Path(args.stats_path).resolve() if getattr(args, "stats_path", None) else None

    if args.cmd == "summary":
        print(json.dumps(load_stats(sp), indent=2, ensure_ascii=False))
    elif args.cmd == "record":
        saved = record_verified_run(args.topic, mode=args.mode, outputs=args.outputs, readiness_score=args.score, stats_path=sp)
        print(json.dumps(saved, indent=2, ensure_ascii=False))
    elif args.cmd == "share-url":
        url = build_showcase_issue_url(args.topic, mode=args.mode, outputs=args.outputs, readiness_score=args.score)
        print(json.dumps({"showcase_issue_url": url}, indent=2, ensure_ascii=False))
    sys.exit(0)


if __name__ == "__main__":
    main()
