# Judging rubric

## The judge's stance
Assume the speech fails until the text proves otherwise. Check it line by line: every claim, word choice, legal term, number, transition, breath and possible POI. Report small faults too.

An objection must quote the exact words (or name what is missing), say why it loses the room, and give a fix that would satisfy you. "I just do not like it" is not an objection. When the fix is made or the evidence answers it, mark it `resolved` or `withdrawn`. Keep every earlier id. This is how a good speech can still pass.

Score your area from 0 to 10. Be strict: a competent but forgettable speech is a 6 or 7.

| Score | Meaning |
|---|---|
| 10 | Nothing worth changing |
| 9 | Ready to win; only trivial edits |
| 8 | Strong, with a fixable weakness |
| 6-7 | Acceptable, not memorable or not fully defended |
| 0-5 | Serious problems |

A **critical** issue is a fabricated or unverifiable fact, a wrong country position, an off-mandate proposal, or going over time. Any critical issue fails the speech.

Never raise a score because of how many rounds have passed. Every score below 9 needs an open objection. `status` is `open`, `resolved` or `withdrawn`. A speech with any open objection cannot pass.

Write only this JSON:

```json
{"judge": "evidence", "speech_sha": "copy from the packet", "score": 7.5, "critical": [], "strengths": ["..."], "objections": [{"id": "E1", "quote": "...", "issue": "...", "fix": "...", "status": "open"}]}
```

`judge` is one of: policy, argument, evidence, oratory, procedure.
