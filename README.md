# 🎤 MUN Speech Architect

**A Claude skill that helps you research, write and defend MUN speeches that sound like a delegate, not a chatbot.**

বাংলা ও English, দুই ভাষাতেই স্পিচ। GSL থেকে crisis committee পর্যন্ত।

## Before and after
> ❌ "In today's interconnected world, the refugee crisis is not just a challenge but a testament to our shared humanity."

> ✅ "Who pays for protection when a crisis outlasts the world's attention? Too often, the country next door."

## Agent team
Analyst → Researcher + Data → Writer → Humanizer → Herald → 5 Judges → PDF

A speech passes only when the weighted score is **9/10 or more**, no judge is below 8 and there is no critical issue. `scripts/score_gate.py` decides. After 5 rounds it stops and tells you what is missing. Scores are AI coaching judgments, not a promise of an award.

A full run uses many agents, so it takes longer and costs more than a quick draft.

## What you get
- Speeches for every slot: opening, GSL, caucus, rebuttal, closing, crisis
- A human-voice guide plus `speech_lint.py` for timing and stock phrasing
- Country research rules that forbid invented statistics and resolutions
- POIs, attack-and-answer prep, bloc strategy, resolution drafting

## Install
**Claude app:** download this repo as a ZIP and upload it where you manage skills.

**Claude Code:**
```bash
git clone https://github.com/istiack-29/mun-speech-architect ~/.claude/skills/mun-speech-architect
# optional: register the agents
mkdir -p ~/.claude/agents && cp ~/.claude/skills/mun-speech-architect/agents/*.md ~/.claude/agents/
# for PDF output
pip install weasyprint   # Bangla also needs a font such as Noto Sans Bengali
```

## Try
```
/gsl Bangladesh, UNHRC, refugee protection, 90 seconds
বাংলায় ৬০ সেকেন্ডের moderated caucus স্পিচ দাও, বাংলাদেশ, climate finance
/evaluate (paste your speech)
```

## Check a draft
```bash
python scripts/speech_lint.py speech.txt --seconds 90
```
It flags habits. It is not an AI detector, and it cannot judge your argument.

## Contribute
Open an issue with a format, committee or phrase we missed. If this helped you in committee, a ⭐ helps other delegates find it.

## Credits
Humanizing rules: [blader/humanizer](https://github.com/blader/humanizer) by Siqi Chen, MIT License (see `vendor/humanizer/`).
