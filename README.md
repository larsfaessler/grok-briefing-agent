# grok-briefing-agent

A small AI agent that turns a topic — or a long document — into a structured,
decision-ready brief, powered by [Grok](https://grok.com) via the xAI API.

Built by [Lars Fässler](https://www.linkedin.com/in/lars-faessler), Junior AI
Developer and MBI candidate at the University of St.Gallen (HSG), to explore
how frontier models can support everyday business research.

## What it does

- **`brief`** — give it a topic, get a Markdown brief with a TL;DR, key facts,
  why it matters, open questions, and suggested next steps.
- **`summarize`** — give it a text/Markdown file, get the five points that
  matter, plus decisions, action items, and open questions.
- **`chat`** — ask Grok a single question from the terminal.

Zero dependencies: pure Python 3.10+ standard library. The xAI API is
OpenAI-compatible, so the client is a thin, readable wrapper around
`POST https://api.x.ai/v1/chat/completions`.

## Quickstart

```bash
git clone https://github.com/larsfaessler/grok-briefing-agent.git
cd grok-briefing-agent

# Get an API key at https://console.x.ai, then:
export XAI_API_KEY=your_key_here

PYTHONPATH=src python3 -m grok_briefing.cli brief "AI agents in retail banking" \
  --audience "retail banking executives" --out brief.md

PYTHONPATH=src python3 -m grok_briefing.cli summarize examples/sample-notes.md

PYTHONPATH=src python3 -m grok_briefing.cli chat "What is Grok Bot good at?"
```

Or install it as a command:

```bash
pip install .
grok-briefing brief "The future of work with AI agents"
```

## Configuration

| Environment variable | Default | Purpose |
| --- | --- | --- |
| `XAI_API_KEY` | — (required) | Your xAI API key from [console.x.ai](https://console.x.ai) |
| `XAI_MODEL` | `grok-4.7` | Model to use, e.g. `grok-4.3` for cheaper/faster runs |
| `XAI_BASE_URL` | `https://api.x.ai/v1` | API base URL |

## Example output

```markdown
## TL;DR
AI agents are moving from chatbots that answer questions to systems that
complete multi-step tasks inside business software...

## Key facts
- ...
```

See [`examples/sample-notes.md`](examples/sample-notes.md) for a document you
can summarize right away.

## Tests

```bash
python3 -m unittest discover -s tests -v
```

Tests run offline against a fake client — no API key needed.

## Roadmap

- [ ] Live web/X search grounding with citations
- [ ] Streaming output
- [ ] Scheduled briefings (daily topic digest to Markdown/email)
- [ ] Grok Bot integration: trigger briefs from chat and post results back
- [ ] Multi-agent mode: researcher + critic + writer

## License

MIT — see [LICENSE](LICENSE).
