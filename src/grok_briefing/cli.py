"""Command-line interface: grok-briefing brief|summarize|chat."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from .agent import briefing, summarize
from .client import GrokAPIError, GrokClient


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="grok-briefing",
        description="Turn topics and documents into structured briefs with Grok.",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    brief = sub.add_parser("brief", help="Write a structured brief on a topic")
    brief.add_argument("topic", help="The topic to brief, e.g. 'AI agents in retail'")
    brief.add_argument("--audience", default="a business reader")
    brief.add_argument("--out", help="Also save the brief to this Markdown file")

    summary = sub.add_parser("summarize", help="Summarize a text/Markdown file")
    summary.add_argument("file", help="Path to the file, or - for stdin")
    summary.add_argument("--out", help="Also save the summary to this Markdown file")

    chat = sub.add_parser("chat", help="Ask Grok a single question")
    chat.add_argument("question")

    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        client = GrokClient.from_env()
        if args.command == "brief":
            result = briefing(client, args.topic, audience=args.audience)
        elif args.command == "summarize":
            text = sys.stdin.read() if args.file == "-" else Path(args.file).read_text()
            result = summarize(client, text)
        else:  # chat
            result = client.chat([{"role": "user", "content": args.question}])
    except GrokAPIError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    print(result)
    out = getattr(args, "out", None)
    if out:
        Path(out).write_text(result + "\n", encoding="utf-8")
        print(f"\nSaved to {out}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
