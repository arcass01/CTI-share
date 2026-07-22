# Known Skill Sources

Curated starting points for skill discovery. This list is used during Phase 1 to supplement search results with known high-quality sources, and during Phase 2 to inform provenance scoring.

> **Trust note:** Inclusion here means a source has a track record worth checking — it does NOT exempt any skill from the Phase 4 security audit. Reputable authors get compromised, repos change hands, and popular names get typosquatted. Verify the exact org/repo spelling (e.g. `anthropics`, not `anthropic-ai`) and always audit the specific commit you intend to install.

---

## Official Repositories (Anthropic)

| Source | URL | Description |
|--------|-----|-------------|
| Anthropic Skills | github.com/anthropics/skills | Official Anthropic skills (PDF, DOCX, PPTX, XLSX, frontend design, skill-creator, etc.) |
| Claude Code | github.com/anthropics/claude-code | Claude Code repo; also hosts the official plugin marketplace (`/plugin marketplace add anthropics/claude-code`) |
| Claude Code Action | github.com/anthropics/claude-code-action | Official GitHub Actions integration |
| Anthropic Cookbook | github.com/anthropics/anthropic-cookbook | Official examples and patterns |
| Anthropic Quickstarts | github.com/anthropics/anthropic-quickstarts | Official starter projects |

## Corporate / Organization Publishers

Companies with engineering reputations at stake — generally high-quality, still audit before install.

| Publisher | URL | Description |
|-----------|-----|-------------|
| Trail of Bits | github.com/trailofbits/skills | Security research firm's skills: vulnerability detection, code audit, reverse engineering workflows |
| Trail of Bits (curated) | github.com/trailofbits/skills-curated | Community skills vetted and redistributed by Trail of Bits — one of the few third-party-reviewed collections |
| Trail of Bits (config) | github.com/trailofbits/claude-code-config | Hardened Claude Code defaults: sandboxing, permissions, hooks patterns |
| Vercel | github.com/vercel-labs/skills | The `npx skills` CLI and the skills.sh registry (reviewed submissions) |
| Supabase | github.com/supabase/agent-skills | Official Supabase development + security guidance skills (`npx skills add supabase/agent-skills`) |
| Every Inc | github.com/EveryInc/compound-engineering-plugin | Plan-work-review-compound workflow plugin (Kieran Klaassen) |
| Composio | github.com/ComposioHQ/awesome-claude-skills | Large curated skill list, organized by category |
| VoltAgent | github.com/VoltAgent/awesome-agent-skills | Very large curated index (1,000+ skills) — index quality high, individual entries unvetted |

## High-Quality Individual Publishers

Established engineers and AI practitioners with public track records. Verify the account matches the person (see Author & Provenance in the security checklist).

| Author | GitHub | Known For |
|--------|--------|-----------|
| Jesse Vincent | obra | `superpowers` — one of the most-used skill/plugin collections; TDD enforcement, multi-skill orchestration. Longtime open-source maintainer (RT, Keyboardio) |
| Seth Hobson | wshobson | `agents` — production multi-harness plugin marketplace: ~190 agents, ~160 skills, ~100 commands |
| Dan Ávila | davila7 | `claude-code-templates` (aitmpl.com) — large template/agent/command collection |
| Daniel Miessler | danielmiessler | `PAI` (Personal AI Infrastructure) — Claude Code-based personal agent stack; respected security professional |
| IndyDevDan | disler | `claude-code-hooks-mastery` and agentic-coding educational repos |
| Corey Haines | coreyhaines31 | `marketingskills` — focused marketing skill collection |
| Matt Van Horn | mvanhorn | `last30days-skill` — multi-platform research aggregation |
| Zubair Trabzada | zubair-trabzada | `geo-seo-claude` — GEO/SEO toolkit |
| ColdIQ (Sacha) | sachacoldiq | GTM/sales skill collection |
| JCodesMore | JCodesMore | Website cloner template |

## High-Signal Reviewers & Researchers

Not (primarily) skill publishers — use these to check sentiment, security history, and ecosystem news during Phases 1, 2, and 4.

| Source | Where | Why it matters |
|--------|-------|----------------|
| Simon Willison | simonwillison.net | Deep, early analysis of the skills ecosystem; frequently flags what's real vs. hype |
| Snyk Security Labs | snyk.io/blog | ToxicSkills study — scanned thousands of ClawHub/skills.sh skills, documented malicious payloads |
| Datadog Security Labs | securitylabs.datadoghq.com | Research on malicious skills and dynamic-context command execution |
| Embrace the Red (Johann Rehberger) | embracethered.com | Prompt-injection and hidden-instruction attack research against Claude Code |
| Cloud Security Alliance | labs.cloudsecurityalliance.org | SKILL.md context-poisoning briefings for CISOs |
| tl;dr sec (Clint Gibler) | tldrsec.com | Weekly security newsletter; tracks AI/agent tooling adoption by security firms |
| OpenSourceMalware.com | opensourcemalware.com | Documents malware campaigns in open-source/skill registries |

Search these sources for `"{skill-name}"` or `"{author}"` before trusting a candidate — a skill that appears in a takedown report is an automatic FAIL.

## Registries & Marketplaces (trust-tiered)

| Registry | Vetting level | Notes |
|----------|--------------|-------|
| anthropics/claude-code plugin marketplace | Official | Highest trust tier |
| trailofbits/skills-curated | Third-party reviewed | Security firm curates entries |
| skills.sh (Vercel) | Reviewed submissions | Entries reviewed for structure/safety; still audit — review depth varies |
| ClawHub (OpenClaw) | **Loosely vetted — treat as untrusted** | Snyk's 2026 ToxicSkills study found active malicious payloads and a 30+ skill malware campaign distributed here. Audit is MANDATORY, weight provenance heavily |
| npm / PyPI (`claude-code-skill`, `claude-skill`) | Unvetted | Standard package-registry risks apply, including install scripts |
| Aggregator sites (claudemarketplaces.com, awesomeclaudeskills.com, etc.) | Unvetted indexes | Useful for discovery only — they mirror GitHub content without review |

## Awesome Lists & Curated Indexes

- `hesreallyhim/awesome-claude-code` — the de facto ecosystem table of contents (commands, CLAUDE.md files, hooks, plugins, skills)
- `ComposioHQ/awesome-claude-skills` — largest categorized community skill list
- `travisvn/awesome-claude-skills` — Claude Code-focused curated list
- `VoltAgent/awesome-agent-skills` — high-volume index (1,000+)
- `BehiSecc/awesome-claude-skills` — curated list
- Also search: `awesome-claude`, `awesome-anthropic`, `claude-code-resources`

## GitHub Topics to Search

- `claude-code-skill`
- `claude-skill`
- `agent-skills`
- `claude-code-plugin`
- `claude-code`
- `anthropic-skill`

## GitHub Search Patterns

Effective queries for finding skills on GitHub:

```
"SKILL.md" in:path claude
".claude/skills" in:path
"user-invocable: true" in:file extension:md
"allowed-tools" in:file extension:md claude
"name:" "description:" in:file path:SKILL.md
```

## Social Channels for Discovery

| Platform | Where to Search |
|----------|----------------|
| Reddit | r/ClaudeAI, r/ClaudeCode, r/ChatGPTPro, r/LocalLLaMA |
| X/Twitter | #ClaudeCode, #ClaudeSkill, "claude code skill"; active authors: @dani_avila7 and the individual publishers above |
| Bluesky | #ClaudeCode, "claude code skill" |
| Hacker News | "claude code" in Show HN, Ask HN |
| YouTube | "claude code skill tutorial", "claude code plugin"; IndyDevDan and similar educators |
| Dev.to | Tagged: claude, anthropic, ai-coding |

## Paid Skill Vendors

| Vendor | Type | Notes |
|--------|------|-------|
| Anthropic Console | Official | May offer premium skills |
| Commercial skill vendors | Various | Growing category; source usually unavailable |

Note: Paid skills cannot be security-audited since source is not available. Flag as "UNABLE TO AUDIT" in comparison charts.
