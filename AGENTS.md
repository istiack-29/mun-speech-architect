# MUN Speech Architect

For any Model UN task (speech, POI, position paper, resolution, evaluation), read `SKILL.md` in this folder and follow it. Paths in it are relative to this folder.

- If you can start subagents, give each file in `agents/` its own. Ignore the Claude-specific `tools:` line and use your equivalent tools.
- If you cannot, play each role in turn and tell the user the judging was self-review.
- If you cannot run Python or browse, say which checks were skipped and mark unverified claims.
