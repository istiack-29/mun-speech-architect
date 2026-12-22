# Judging rubric

Score your area from 0 to 10. Be strict: a competent but forgettable speech is a 6 or 7.

| Score | Meaning |
|---|---|
| 10 | Nothing worth changing |
| 9 | Ready to win; only trivial edits |
| 8 | Strong, with a fixable weakness |
| 6-7 | Acceptable, not memorable or not fully defended |
| 0-5 | Serious problems |

A **critical** issue is a fabricated or unverifiable fact, a wrong country position, an off-mandate proposal, or going over time. Any critical issue fails the speech.

Never raise a score because of how many rounds have passed. Every score below 9 needs a specific fix.

Write only this JSON:

```json
{"judge": "evidence", "speech_sha": "copy from the packet", "score": 7.5, "critical": [], "strengths": ["..."], "fixes": ["..."]}
```

`judge` is one of: policy, argument, evidence, oratory, procedure.
