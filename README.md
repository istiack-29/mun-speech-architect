<div align="center">

# 🎤 MUN Speech Architect

**Research it. Write it. Cross-examine it. Then deliver it.**

A multi-agent Model United Nations speech workshop, in English and বাংলা.

![tests](https://github.com/istiack-29/mun-speech-architect/actions/workflows/test.yml/badge.svg)

[Quick start](#quick-start) · [How it works](#how-it-works) · [The pass rule](#the-pass-rule) · [Limits](#limits)

</div>

---

## Why
A speech can sound impressive and still collapse at the first POI. Here the draft has to survive five judges who start from **reject**.

## Features
| | |
|---|---|
| 🧠 **Analysis** | Country interests, committee mandate, the strongest attack on you |
| 🔎 **Research** | Sourced policy, law and UN action |
| 📊 **Statistics** | Tiered sources, computed trends, automatic completeness checks |
| ✍️ **Human voice** | Built-in rules against AI-sounding writing |
| ⚖️ **Hostile judging** | Line-by-line objections, answered with fixes or proof |
| 📄 **PDF** | Print-ready speech, delivery notes, POIs and sources |

## How it works
```mermaid
flowchart LR
  B[Brief] --> A[Analyst] --> R[Researcher]
  A --> D[Statistician]
  R --> W[Writer]
  D --> W
  W --> H[Humanizer] --> E[Herald] --> J[5 Judges]
  J --> G{Gate}
  G -- revise --> W2[Writer and Advocate] --> H
  G -- pass --> P[PDF]
  G -- stop --> S[Honest report]
```

## The pass rule
All of these, checked by `scripts/score_gate.py`:
- Weighted score of **9.0 or more**: policy 30, argument 25, evidence 20, oratory 15, procedure 10
- No judge below **8**
- **No critical issue and no open objection**
- Every judge scored the exact current text

It stops after 8 rounds, or after two rounds without progress, and reports what is still wrong.

## Quick start
```bash
git clone https://github.com/istiack-29/mun-speech-architect ~/.claude/skills/mun-speech-architect
mkdir -p ~/.claude/agents
cp ~/.claude/skills/mun-speech-architect/agents/*.md ~/.claude/agents/
pip install weasyprint
```
Bangla PDFs also need a font such as Noto Sans Bengali. In the Claude app, upload the repo ZIP as a skill.

Then ask:
```
/gsl Bangladesh, UNHRC, refugee protection, 90 seconds, full team
বাংলাদেশ, climate finance, ৬০ সেকেন্ডের স্পিচ, পুরো টিম দিয়ে
```

## Project layout
| Path | Contents |
|---|---|
| `SKILL.md` | The orchestrator |
| `agents/` | One file per team member |
| `references/` | MUN formats, law, research, statistics, voice and judging |
| `scripts/` | Score gate, statistics check, speech lint, PDF builder |
| `examples/` | Speech shapes |
| `tests/` | `python -m unittest discover -s tests` |

## Limits
- Scores are AI coaching judgments, not a promise of an award.
- Scripts check structure and arithmetic. You must still open the sources.
- Separate, independent agents need a tool with subagents, such as Claude Code. Otherwise one model plays each role.
- A full run costs more time and usage than a quick draft.
- No tool can promise that text passes an AI detector.

## Contributing
Open an issue with a committee, format or failure you found. ⭐ the repo if it helped you in committee.

## Acknowledgements
The writing-voice rules are adapted from [Humanizer](https://github.com/blader/humanizer) by Siqi Chen (MIT). See [notices](THIRD_PARTY_NOTICES.md).
