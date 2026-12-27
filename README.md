<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.png">
  <img src="assets/banner-light.png" alt="MUN Speech Architect" width="760">
</picture>

### Research it. Write it. Attack it. Judge it. Deliver it.

**A multi-agent Model United Nations speech studio that makes every draft earn its place at the podium.**

[![tests](https://github.com/istiack-29/mun-speech-architect/actions/workflows/test.yml/badge.svg)](https://github.com/istiack-29/mun-speech-architect/actions/workflows/test.yml)
![license](https://img.shields.io/badge/license-MIT-blue)
![agents](https://img.shields.io/badge/agents-15-6f42c1)
![python](https://img.shields.io/badge/python-3.10%2B-3776ab)
![language](https://img.shields.io/badge/language-English-lightgrey)

[Quick start](#-quick-start) · [The team](#-the-team) · [Pipeline](#-pipeline) · [Quality gate](#-the-quality-gate) · [Commands](#-commands) · [Limits](#-limits)

</div>

---

## ✨ Why it exists
A speech can sound brilliant and still collapse at the first Point of Information. Here, a full-team draft is attacked by a red team, then examined by **five independent judges who start from reject**.

| Typical AI draft | MUN Speech Architect |
|---|---|
| Writes immediately | Sets strategy and a win condition first |
| Facts from memory | Sourced claims, checked figures, an explicit "Unverified" list |
| Praises itself | Hostile judges with line-by-line objections |
| Ends at the text | POI card, fallback version, delivery script and PDF |

## 🌍 Use it anywhere

| Platform | How | What you get |
|---|---|---|
| Claude Code | `python install.py claude` | Skill, subagents and scripts |
| Codex | `python install.py codex` | Skill in `~/.agents/skills` |
| Cursor | `python install.py cursor` | Skill in `~/.agents/skills` |
| claude.ai | Upload the release zip as a skill | Skill; scripts need code execution |
| Other coding agents | Open this folder; they read [`AGENTS.md`](AGENTS.md) | Depends on the tool |
| ChatGPT, Gemini or any chat | Paste [`PROMPT.md`](PROMPT.md) | A lighter version: no scripts, self-review only |

Add `--project` to install into the current folder. Features depend on whether the tool can browse, run Python and start subagents.

## 🚀 Quick start

**Claude Code** (recommended: agents run as independent subagents)
```bash
git clone https://github.com/istiack-29/mun-speech-architect ~/.claude/skills/mun-speech-architect
mkdir -p ~/.claude/agents
cp ~/.claude/skills/mun-speech-architect/agents/*.md ~/.claude/agents/
pip install weasyprint   # only needed for PDF export
```

**Claude app:** upload the repository ZIP as a skill.

Then ask:
```text
/gsl Bangladesh, UNHRC, refugee protection, 90 seconds, full team
```

## 🧠 The team

| Stage | Agent | Responsibility | Delivers |
|---|---|---|---|
| Strategy | `mun-analyst` | Mandate, interests, power map, win condition | `analysis.md` |
| Evidence | `mun-researcher` | Policy, law, UN action, counter-evidence | `research.md` |
| Evidence | `mun-data` | Figures traced to original publications | `data.json`, `data.md` |
| Drafting | `mun-writer` | Speech built for the ear | `speech.md` |
| Stress test | `mun-redteam` | Hardest attacks, POIs and rebuttals | `redteam.md` |
| Editing | `mun-humanizer` | Fixes writing habits, then checks for meaning drift | `speech.md`, `humanizer.md` |
| Court | `mun-herald` | One neutral packet for all judges | `packet.md` |
| Court | 5 × `mun-judge-*` | Policy, argument, evidence, oratory, procedure | `round-R/*.json` |
| Court | `mun-advocate` | Answers each objection with a fix or proof | `rebuttal.md` |
| Delivery | `mun-coach` | Pauses, pacing, POI card, drills | `coaching.md` |
| Delivery | `mun-pdf` | Print-ready A4 document | `speech.pdf` |

## 🔁 Pipeline

```mermaid
flowchart TD
  B([Brief]) --> A[Analyst]
  A --> R[Researcher] & D[Statistician]
  R & D --> W[Writer]
  W --> X[Red team]
  X --> W2[Writer repairs] --> H[Humanizer] --> E[Herald]
  E --> J[5 independent judges]
  J --> G{Score gate}
  G -- revise --> F[Writer fixes] --> HU[Humanizer] --> AD[Advocate] --> E
  G -- pass or stop --> C[Coach] --> P([PDF])
```

## ⚖️ The quality gate
`scripts/score_gate.py` decides, not the writer. A pass needs **all** of:

- Weighted score of **9.0 or higher**
- **No judge below 8**
- **Zero** critical issues and **zero** open objections
- Every judge scoring the **exact current text** (verified by hash)

| Judge | Policy | Argument | Evidence | Oratory | Procedure |
|---|---|---|---|---|---|
| Weight | 30% | 25% | 20% | 15% | 10% |

The loop stops after 8 rounds, or two rounds without progress, and reports honestly what still blocks a pass.

## 🗣 The humanizer
It measures its own edits instead of trusting them.

```bash
python scripts/humanize.py edited.md --seconds 60 --against original.md
```

- **Line-by-line findings** with a suggested fix for each.
- **Habit score** out of 100, to compare drafts. It is not an AI-detector score.
- **Meaning guard** flags changed numbers, names, negations and commitment words ("will" to "may").
- **Fast playbook** loaded first; the full rule set only when needed.

The guard matches words, so it cannot catch every change in meaning. Read the edit yourself.

## 🎛 Commands
Plain English works equally well.

| Area | Commands |
|---|---|
| Speeches | `/speech` `/opening` `/gsl` `/mod` `/closing` `/rebuttal` `/crisis` `/position` |
| Research | `/country` `/agenda` `/committee` `/treaties` `/evidence` `/sources` `/voting` |
| Debate | `/poi` `/counterpoi` `/counter` `/bloc` `/defend` `/attack` |
| Writing | `/resolution` `/amendment` `/positionpaper` `/polish` `/shorten` `/expand` `/humanize` `/timing` `/evaluate` |

**Modes:** Standard, Competitive, Aggressive, Diplomatic, Emotional, Evidence-heavy, Custom.

## 🛠 Tools

```bash
python scripts/humanize.py speech.txt --seconds 90       # habits, timing, meaning guard
python scripts/stats_check.py run/data.json              # completeness and arithmetic
python scripts/score_gate.py run/round-1 --speech run/speech.md
python scripts/build_pdf.py run/final.md -o run/speech.pdf
python -m unittest discover -s tests
```

## 📁 Project layout

```text
SKILL.md        orchestrator
agents/         one contract per team member
references/     formats, procedure, law, research, statistics, voice, rubric
scripts/        score gate, statistics check, speech lint, PDF builder
examples/       speech shapes
tests/          unit tests for the scripts
```

## ⚠️ Limits
- **English only.**
- Scores are AI coaching judgments, not a promise of an award.
- Scripts check structure and arithmetic. **Open the sources yourself** before committee.
- Judges are truly independent only where subagents are available; otherwise it is self-review.
- A full run costs more time and usage than a quick draft.
- No tool can promise that text passes an AI detector. Follow your conference's AI policy.

## 🤝 Contributing
Open an issue with the committee, format or failure you found. Run the tests before a pull request.

## 🎨 Brand assets
Transparent PNG and SVG files are in [`assets/`](assets): a banner and logo for light and dark backgrounds, plus a square icon.

## 📈 Stars and views
![Views](https://komarev.com/ghpvc/?username=istiack-29-mun-speech-architect&label=views&color=0E2A47)

![Star history](assets/stars.svg)

## 📜 License and credits
[MIT](LICENSE). Writing-voice rules are adapted from [Humanizer](https://github.com/blader/humanizer) by Siqi Chen (MIT); see [notices](THIRD_PARTY_NOTICES.md).
