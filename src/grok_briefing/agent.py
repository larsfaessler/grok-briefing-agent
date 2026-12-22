"""Briefing agent logic: turns a topic or a document into a structured brief."""

from __future__ import annotations

from .client import GrokClient

BRIEF_SYSTEM_PROMPT = """You are a research briefing agent.
Given a topic, produce a concise, decision-ready brief in Markdown with exactly
these sections:

## TL;DR
Two or three sentences.

## Key facts
- Bullet points with the most important, verifiable facts.

## Why it matters
Who is affected and what changes for them.

## Open questions
- What is still unclear or contested.

## Suggested next steps
- Concrete actions a reader could take this week.

Be specific, avoid filler, and flag uncertainty instead of inventing facts."""

SUMMARY_SYSTEM_PROMPT = """You summarize documents for busy readers.
Produce Markdown with: a one-sentence summary, the five most important points
as bullets, any decisions or action items mentioned, and open questions.
Stay faithful to the source text; do not add outside information."""


def briefing(client: GrokClient, topic: str, audience: str = "a business reader") -> str:
    return client.chat(
        [
            {"role": "system", "content": BRIEF_SYSTEM_PROMPT},
            {
                "role": "user",
                "content": f"Topic: {topic}\nAudience: {audience}\nWrite the brief.",
            },
        ]
    )


def summarize(client: GrokClient, text: str) -> str:
    return client.chat(
        [
            {"role": "system", "content": SUMMARY_SYSTEM_PROMPT},
            {"role": "user", "content": f"Summarize this document:\n\n{text}"},
        ]
    )
