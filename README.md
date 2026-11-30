# tech-content-craft

An agent skill for planning, writing, editing and quality-checking social and long-form content for technical audiences (developers, engineers, founders, product people), in your own voice.

It asks a few stepped questions first, then walks through strategy, the brief, story angles, the hook-to-loop spine, tech credibility, per-platform adaptation (LinkedIn, X, Instagram, TikTok, Shorts, Hacker News, Reddit, dev.to, newsletter), a pre-publish checklist and measurement.

## Install

### Claude Code

Clone into your personal skills folder (available in every project):

```bash
git clone https://github.com/solomonmarvel97/tech-content-craft ~/.claude/skills/tech-content-craft
```

Or for one project only, clone into `.claude/skills/tech-content-craft` inside that project. Restart Claude Code, then ask for a post, thread or content plan, or run `/tech-content-craft`.

### Claude (claude.ai and the desktop app)

1. Download this repo as a ZIP (green **Code** button, then **Download ZIP**), or run `git archive -o tech-content-craft.zip HEAD`.
2. Make sure the ZIP contains a single `tech-content-craft` folder with `SKILL.md` inside it (rename the extracted folder if GitHub named it `tech-content-craft-main`, then zip that folder).
3. Go to **Settings, Capabilities, Skills**, choose **Upload skill**, and select the ZIP. Skills need code execution / file creation turned on, and availability depends on your plan.
4. Start a chat and ask for a post. Claude loads the skill when your request matches its description.

### ChatGPT

ChatGPT has no standard way to load a `SKILL.md` folder, so use it as a custom GPT or a Project:

1. Create a custom GPT (**Explore GPTs, Create**) or a Project.
2. Paste the contents of `SKILL.md` into the Instructions field.
3. Upload everything in `references/` and `assets/` as knowledge or project files. `SKILL.md` points to them by path, so tell it in the instructions: "Files named in this guide are in your knowledge files."
4. Skip `scripts/lint_draft.py` unless Code Interpreter is on; it is optional.

If your ChatGPT plan offers native Skills upload, the same ZIP from the Claude steps should work there.

## Layout

- `SKILL.md`: entry point and core rules
- `references/`: strategy, hooks, storytelling, platforms, QA checklist and more
- `assets/`: brief, results and voice-profile templates
- `scripts/lint_draft.py`: optional draft linter (Python 3.10+, standard library only)
- `evals/`: eval prompts and trigger queries

## License

MIT
