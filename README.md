# CTI Share

Free, practical AI skills, prompts, and templates for founders, business owners, and operators — shared by [Adam Casson](https://www.linkedin.com/in/adamcasson) (Casson Technologies / Adviserry).

Everything here is MIT licensed. Use it, adapt it, ship it. Attribution is appreciated but not required.

## What's Inside

| Asset | Type | What it does |
|-------|------|--------------|
| [Slop Detector](skills/slop-detector/) | Claude skill | Detects AI-generated text and marketing jargon, and cleans up your own drafts before you post them. Includes a zero-dependency Python analyzer. |
| [Conversion Copywriter](skills/conversion-copywriter/) | Claude skill | Reviews and scores your landing pages, headlines, CTAs, and pricing copy using proven frameworks (AIDA, PAS, BAB), with specific before/after rewrites. |
| [AEO: Answer-First Content](skills/aeo-answer-first/) | Claude skill | Structures your content so AI answer engines cite you as the source instead of just ranking you. Writes answer-first pages from a real customer question, or scores an existing page out of 10 on citability and hands back the rewrites. |
| [Skill Scout](skills/skill-scout/) | Claude skill | Finds, compares, security-audits, and installs Claude Code skills from the open ecosystem — so you don't have to vet them by hand. |
| [CASA Prep](skills/casa-prep/) | Claude skill | Gets your app ready for a Google CASA / OWASP ASVS security assessment before you pay a lab. Scans your codebase, maps findings to the public CASA requirements, and hands you a prioritized fix list plus an evidence checklist. Zero-dependency Python scanner. |
| [prompts/](prompts/) | Prompts | Reusable prompts for common founder workflows (growing). |
| [templates/](templates/) | Templates | Documents, checklists, and worksheets (growing). |

## How to Use a Skill

Skills work with [Claude Code](https://claude.com/claude-code) and Claude apps that support custom skills.

**Claude Code (CLI or web):**

```bash
# From your project root — copies the skill into your project
mkdir -p .claude/skills
cp -r <path-to-this-repo>/skills/slop-detector .claude/skills/

# Or install for all your projects
cp -r <path-to-this-repo>/skills/slop-detector ~/.claude/skills/
```

Then just ask Claude naturally ("check this post for AI slop") or invoke it directly.

**Don't use Claude Code?** Each skill's `SKILL.md` is plain markdown. Open it, copy the whole thing into any capable AI chat, paste your content after it, and you'll get most of the value.

**Quick download without cloning:** on any folder above, GitHub's `Code → Download ZIP` works, or grab a single file with the `Raw` button.

## Repo Structure

```
skills/       Claude skills (each folder is self-contained: SKILL.md + references)
prompts/      Copy-paste prompts for specific jobs
templates/    Documents, checklists, worksheets
```

## Why This Exists

I run into the same problems most founders do — content that sounds like a robot wrote it, landing pages that don't convert, too many tools to vet. When I build something that fixes one of those problems, I'll put a shareable version here.

Follow along on [LinkedIn](https://www.linkedin.com/in/adamcasson) for new additions.

## License

[MIT](LICENSE) — free for personal and commercial use.
