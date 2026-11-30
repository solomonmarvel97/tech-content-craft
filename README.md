# tech-content-craft

An agent skill for planning, writing, editing and quality-checking social and long-form content for technical audiences (developers, engineers, founders, product people), in your own voice.

It asks a few stepped questions first, then walks through strategy, the brief, story angles, the hook-to-loop spine, tech credibility, per-platform adaptation (LinkedIn, X, Instagram, TikTok, Shorts, Hacker News, Reddit, dev.to, newsletter), a pre-publish checklist and measurement.

## Install

Copy this folder into your skills directory, for example:

```bash
git clone https://github.com/solomonmarvel97/tech-content-craft ~/.claude/skills/tech-content-craft
```

## Layout

- `SKILL.md`: entry point and core rules
- `references/`: strategy, hooks, storytelling, platforms, QA checklist and more
- `assets/`: brief, results and voice-profile templates
- `scripts/lint_draft.py`: optional draft linter (Python 3.10+, standard library only)
- `evals/`: eval prompts and trigger queries

## License

MIT
