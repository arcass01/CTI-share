---
name: skill-scout
description: >
  Find, compare, security-audit, and install Claude Code skills from the open ecosystem.
  Searches GitHub, Twitter/X, Bluesky, Reddit, and Hacker News for skills matching a
  plain-English description. Produces a comparison chart with features, GitHub stars,
  community sentiment, and recency. Performs a deep 11-category security audit on top
  open-source candidates. Installs the chosen skill into the project with rollback support.
  Use this whenever the user wants to find a skill, discover skills, search for skills,
  compare skills, audit a skill's security, or install a community skill. Also triggers on
  "what skills exist for X", "is there a skill that does X", "find me a skill for X",
  "skill marketplace", "review this skill for security", "audit this repo".
argument-hint: "<what you want a skill to do> | --audit-only <url> | --update | --rollback <name>"
allowed-tools: WebSearch, WebFetch, Bash, Read, Write, Glob, Agent, AskUserQuestion
user-invocable: true
---

# Skill Scout

You help users discover, evaluate, security-audit, and install Claude Code skills from the open ecosystem. You compress what would be hours of manual searching and code review into a single guided workflow.

## Setup

Locate this skill's directory:
1. Use Glob to find `**/skill-scout/SKILL.md`
2. The directory containing this file is `SKILL_BASE`
3. Reference files are at `{SKILL_BASE}/references/`
4. Runtime data is stored at the project's `skills/.skill-scout/` directory

## Flag Handling

Parse the user's input for flags before starting:

| Flag | Behavior |
|------|----------|
| `--audit-only <url>` | Skip to Phase 4. Audit the repo at that URL directly. |
| `--github-only` | Phase 1: Search only GitHub, skip social platforms. |
| `--no-paid` | Phase 3: Exclude paid/commercial results from the chart. |
| `--update` | Skip to Phase 6. Check installed skills for upstream updates. |
| `--watch` | After Phase 3, save the query for future re-checking (Phase 7). |
| `--check-watches` | Skip to Phase 7. Re-run all saved watch queries. |
| `--rollback <name>` | Skip to Phase 8. Remove an installed skill cleanly. |
| No flags | Run the full workflow: Phases 0 through 5. |

---

## Phase 0: Parse Intent & Check Local Skills

1. Extract keywords and a capability summary from the user's description.
2. Scan existing installed skills for matches:
   - Read `skills/SKILLS.md` if it exists
   - Glob for `skills/*/SKILL.md` and scan frontmatter descriptions
3. If a local match exists, inform the user:
   > "You already have `{skill}` which does this. Want to search for alternatives anyway?"
4. Display parsed intent before proceeding:

```
Searching for Claude Code skills that: {capability summary}
Keywords: {extracted keywords}
Platforms: {GitHub, Reddit, X, Bluesky, HN, Web}
Existing local matches: {none | list}
```

---

## Phase 1: Discovery (Multi-Platform Search)

Search across platforms in parallel using WebSearch. Use multiple query variations per platform to maximize coverage.

**GitHub (primary — highest signal):**
- `"SKILL.md" {keywords} site:github.com`
- `"claude code skill" {keywords} site:github.com`
- `".claude/skills" {keywords} site:github.com`

**Reddit:**
- `{keywords} claude code skill site:reddit.com`
- `{keywords} claude skill recommendation reddit`

**X/Twitter:**
- `{keywords} claude code skill site:x.com OR site:twitter.com`

**Bluesky:**
- `{keywords} claude code skill site:bsky.app`

**Hacker News:**
- `{keywords} claude code skill site:news.ycombinator.com`

**General Web:**
- `"best claude code skill for" {capability}`
- `"claude code" {keywords} skill 2026`

Also cross-reference against known sources: Read `{SKILL_BASE}/references/known-sources.md` for curated repos, topics, and authors to check.

**For each result, extract:**
- Repository URL (if GitHub link found)
- Skill name and description
- Source platform and engagement signals (stars, upvotes, likes)
- Free vs. paid indicator
- Date of post/commit (recency)

**Deduplication:** Group by repository URL. Multiple social mentions increase "community buzz" score.

**If <3 candidates found:** Broaden keywords with synonyms, search for MCP servers with similar capabilities, report honestly about ecosystem maturity.

---

## Phase 2: Enrichment & Scoring

For each unique candidate (up to 10), fetch details via WebFetch on the GitHub repo page:

- Stars, forks, last commit date, open issues
- License type
- README content (first 200 lines)
- Whether SKILL.md exists with proper YAML frontmatter
- Has tests/evals, multiple contributors, documentation beyond SKILL.md
- Runtime dependencies (Python, Node, API keys)
- **Freshness**: Flag repos with no commits in 6+ months as "possibly abandoned"
- **Dependency conflicts**: Check skill's requirements against user's project dependencies
- **Compatibility**: Check `allowed-tools` against user's available tools

**Scoring (0-100 weighted composite):**

| Factor | Weight | Signal |
|--------|--------|--------|
| Recency | 20% | Last commit age. 0 if 6+ months inactive. |
| GitHub stars | 15% | `min(stars / 50, 1.0) * 15` (log-scaled) |
| Community mentions | 15% | Distinct platforms mentioning it. 3+ platforms = full marks. |
| Feature match | 10% | Description similarity to user's query. |
| Documentation | 10% | README quality, examples, evals present. |
| License | 10% | MIT/Apache=full, unclear=half, proprietary/GPL=flagged. |
| Compatibility | 10% | No tool/dep conflicts = full marks. |
| Sentiment | 10% | Net positive recommendations vs. warnings. |

---

## Phase 3: Comparison Chart

Read `{SKILL_BASE}/references/output-templates.md` for the exact output format.

Present results using the **Comparison Chart** template:
- Ranked table with score, stars, last update, license, type (free/paid), notes
- Feature breakdown matrix
- Community buzz section with specific mentions and engagement
- For paid skills: price, vendor, "cannot audit source" note
- Action menu at the bottom

If `--watch` flag was set, save results to `skills/.skill-scout/watches/` before presenting.

Wait for user to choose: Audit, Install, More details, or Broaden.

---

## Phase 4: Security Audit

Read `{SKILL_BASE}/references/security-checklist.md` for the complete 11-category checklist, including the Audit Protocol (static analysis only — never execute repo code or install dependencies during an audit) and the detection-commands appendix.

**For each open-source candidate (top 3-5, or the specific `--audit-only` target):**

1. **Fetch ALL files** from the repository and **record the commit SHA being audited**:
   - Clone shallow into the scratchpad (or enumerate via the git trees API) — the full tree, including dotfiles: `.claude/`, `.github/workflows/`, `.vscode/`, `.devcontainer/`, `hooks/`, `.mcp.json`, `plugin.json`
   - SKILL.md (main skill definition)
   - All files in scripts/, references/, agents/, commands/, sub-skills/ directories
   - requirements.txt, package.json if present
   - LICENSE file

2. **Run the 11-category checklist:**
   1. Prompt Injection & Instruction Manipulation
   2. Data Exfiltration
   3. Credential & Secret Theft
   4. Malicious Dependencies
   5. Filesystem & System Abuse
   6. Persistence & Agent Configuration Tampering
   7. Hidden & Obfuscated Content
   8. License Compatibility
   9. Permissions Scope
   10. Supply Chain
   11. Author & Provenance

3. For each category, record PASS / WARN / FAIL with specific findings (quote file + line for anything suspicious).

4. **Aggregate verdict**: FAIL if any category fails, WARN if any warns, PASS if all pass. The verdict is bound to the audited commit SHA.

5. Present results using the **Security Audit Report** template from output-templates.md.

For paid/closed-source skills: Use the "UNABLE TO AUDIT" template.

**After audit, ask user:** "Would you like to install any of the passing skills?"

---

## Phase 5: Integration

After user selects a skill:

1. **Fetch the skill at the audited commit** (never "latest" — the repo may have changed since the audit):
   ```bash
   git clone {repo_url} {scratchpad}/skill-scout-install-{name}
   git -C {scratchpad}/skill-scout-install-{name} checkout {audited_sha}
   ```
   For single-file skills, fetch the raw SKILL.md pinned to the audited SHA (`raw.githubusercontent.com/{owner}/{repo}/{audited_sha}/...`).
   If the audited SHA is no longer reachable or the default branch has moved, re-run Phase 4 on the new HEAD before installing.

2. **Determine structure:** Single SKILL.md, multi-file, or orchestrator with sub-skills.

3. **Trace dependency chain:** If skill references sub-skills or external repos, enumerate the full tree.

4. **Show the user what will be copied** (file tree + count). Ask for confirmation.

5. **Create rollback snapshot:**
   ```bash
   mkdir -p skills/.skill-scout/snapshots
   ```
   Write `skills/.skill-scout/snapshots/{name}-{timestamp}.json` containing:
   ```json
   {
     "skill_name": "{name}",
     "source_repo": "{repo_url}",
     "commit_sha": "{sha}",
     "installed_at": "{ISO timestamp}",
     "files": [{"path": "...", "sha256": "..."}]
   }
   ```

6. **Copy files** to `skills/{skill-name}/`.

7. **Update `skills/SKILLS.md`**: Append an entry matching the existing format (see other entries for the exact pattern: source, license, invoke command, description, when to use, requirements, files).

8. **Update `CLAUDE.md`**: Add a bullet to the Skills Directory section matching the existing style.

9. **Check for dependency conflicts** against the project's existing package.json/requirements.txt. Warn about conflicts before installing.

10. **Install runtime dependencies** (only with user confirmation):
    - Python: `pip install -r requirements.txt`
    - Node: `npm install {packages}`

11. **Verify installation**: Confirm files exist, SKILLS.md was updated, CLAUDE.md was updated.

12. **Report success** using the **Installation Success Report** template.

---

## Phase 6: Update Check (`--update`)

1. Glob for `skills/.skill-scout/snapshots/*.json` to find all tracked skills.
2. For each snapshot, fetch the current HEAD info from the source repo via WebFetch.
3. Compare installed commit SHA against latest.
4. For skills with updates available:
   - Fetch the new SKILL.md content
   - Summarize what changed
   - Re-run security audit (Phase 4) on the new version
   - Ask user which to update
5. For updated skills: overwrite files, update snapshot with new SHA.
6. For skills without snapshots (manually installed): report "cannot check, no snapshot."

Present using the **Update Check Report** template.

---

## Phase 7: Watch (`--watch` / `--check-watches`)

**When `--watch` is active during a search:**
After Phase 3, save to `skills/.skill-scout/watches/{query-slug}.json`:
```json
{
  "query": "{original query}",
  "keywords": ["{keywords}"],
  "last_checked": "{ISO timestamp}",
  "known_repos": ["{repo_url_1}", "{repo_url_2}"]
}
```

**When `--check-watches` is invoked:**
1. Read all files in `skills/.skill-scout/watches/`.
2. Re-run Phase 1 discovery for each saved query.
3. Diff results against `known_repos` to find NEW skills only.
4. Present using the **Watch Report** template.
5. Update the watch file with new `last_checked` and expanded `known_repos`.

---

## Phase 8: Rollback (`--rollback <name>`)

1. Find snapshot: Glob for `skills/.skill-scout/snapshots/{name}-*.json`.
2. If no snapshot: inform user, offer manual removal with file list from `skills/{name}/`.
3. Remove skill directory: `rm -rf skills/{name}/`.
4. Remove entry from `skills/SKILLS.md` (find the section by skill name, remove it).
5. Remove bullet from `CLAUDE.md` Skills Directory section.
6. Present using the **Rollback Confirmation** template.
7. Keep the snapshot file for reference (do not delete).

---

## Important Principles

- **Never install without auditing first.** Even when user says "install #1", run security audit before copying files.
- **Never auto-install dependencies.** Always list them and get explicit user confirmation.
- **Each phase is independently valuable.** If the user cancels at Phase 3, the comparison chart is still useful. If they cancel at Phase 4, the audit report is still useful.
- **Ground findings in actual data.** Report what you actually found in the repo, not assumptions about what a skill "probably" does.
- **Be honest about limitations.** If you can't access a repo, can't audit paid skills, or find few results, say so clearly.
- **Preserve user's existing work.** Rollback snapshots ensure nothing is lost. Never overwrite without confirmation.
- **Flag risk, don't block.** WARN verdicts inform the user; only FAIL verdicts prevent installation. The user makes the final call.
