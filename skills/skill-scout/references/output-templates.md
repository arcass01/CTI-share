# Output Templates

Templates for skill-scout's user-facing output across all phases.

---

## Comparison Chart (Phase 3)

```
## Skill Scout Results: "{user's query}"

Searched: GitHub, Reddit, X, Bluesky, Hacker News, Web
Found: {N} candidates ({M} free, {P} paid)

### Comparison Chart

| # | Skill | Source | Stars | Last Update | License | Type | Score | Notes |
|---|-------|--------|-------|-------------|---------|------|-------|-------|
| 1 | {name} | {author/repo} | {N} | {relative time} | {license} | Free | {N}/100 | {1-line note} |
| 2 | {name} | {author/repo} | {N} | {relative time} | {license} | Free | {N}/100 | {1-line note} |
| 3 | {name} | {vendor.com} | N/A | N/A | Proprietary | Paid (${price}) | {N}/100 | Cannot audit source |

### Feature Breakdown

| Feature | {skill-1} | {skill-2} | {paid-skill} |
|---------|-----------|-----------|--------------|
| Core capability | {yes/no} | {yes/no} | {yes/no} |
| Sub-skills | {count} | {count} | {count or "Unknown"} |
| Requires API keys | {list or "None"} | {list or "None"} | {list or "Account required"} |
| Multi-file | {yes (N files) / no} | {yes/no} | N/A |
| Has tests/evals | {yes/no} | {yes/no} | Unknown |
| Python required | {yes/no} | {yes/no} | N/A |
| Compatibility issues | {none or list} | {none or list} | N/A |

### Community Buzz

- **{skill-1}**: {mention summary with platform, engagement metrics}
- **{skill-2}**: {mention summary}
- **{paid-skill}**: {mention summary or "Vendor-promoted only"}

### What would you like to do?

1. **Audit** — Run security review on the top open-source candidates
2. **Install #N** — Install a specific skill (auto-audits first)
3. **More details on #N** — Deep-dive into a specific skill
4. **Broaden search** — Try different keywords or platforms
```

---

## Security Audit Report (Phase 4)

```
## Security Audit: {skill-name} ({author/repo})

**Verdict: {PASS / WARN / FAIL}** (audited at commit {SHA short})

| # | Category | Result | Findings |
|---|----------|--------|----------|
| 1 | Prompt Injection & Instruction Manipulation | {PASS/WARN/FAIL} | {1-line summary} |
| 2 | Data Exfiltration | {PASS/WARN/FAIL} | {1-line summary} |
| 3 | Credential & Secret Theft | {PASS/WARN/FAIL} | {1-line summary} |
| 4 | Malicious Dependencies | {PASS/WARN/FAIL} | {1-line summary} |
| 5 | Filesystem & System Abuse | {PASS/WARN/FAIL} | {1-line summary} |
| 6 | Persistence & Agent Config Tampering | {PASS/WARN/FAIL} | {hooks, settings, MCP, dynamic context} |
| 7 | Hidden & Obfuscated Content | {PASS/WARN/FAIL} | {1-line summary} |
| 8 | License Compatibility | {PASS/WARN/FAIL} | {license type and implications} |
| 9 | Permissions Scope | {PASS/WARN/FAIL} | {tools requested and risk level} |
| 10 | Supply Chain | {PASS/WARN/FAIL} | {dependency status} |
| 11 | Author & Provenance | {PASS/WARN/FAIL} | {account age, history, adverse reports} |

**Files reviewed**: {count} files across {directories} (full tree including dotfiles)
**Risk level**: {LOW / MEDIUM / HIGH}

{If WARN or FAIL, add detailed explanation of each finding with exact file:line quotes}
```

For paid/closed-source skills:

```
## Security Audit: {skill-name} ({vendor.com})

**Verdict: UNABLE TO AUDIT**

This is a closed-source/paid skill. Source code is not publicly available for review.
Risk cannot be assessed. Proceed at your own discretion.

**Recommendation**: Check vendor reputation, reviews, and terms of service before purchasing.
```

---

## Installation Success Report (Phase 5)

```
## Installed: {skill-name}

**Source**: {author/repo} ({commit SHA short})
**Location**: skills/{skill-name}/
**Invoke**: /{invoke-command} {args}

### Files added
{file tree of what was copied}

### Updated
- skills/SKILLS.md (added entry #{N})
- CLAUDE.md (added to Skills Directory)

### Runtime dependencies
{None, or list of what was installed}

### Rollback
To remove this skill: `/skill-scout --rollback {skill-name}`
Snapshot saved: skills/.skill-scout/snapshots/{skill-name}-{timestamp}.json
```

---

## Update Check Report (Phase 6)

```
## Skill Update Check

| Skill | Installed | Latest | Status | Changes |
|-------|-----------|--------|--------|---------|
| {name} | {SHA short} | {SHA short} | Up to date | — |
| {name} | {SHA short} | {SHA short} | **Update available** | {1-line summary} |
| {name} | N/A | N/A | No snapshot (manually installed) | Cannot check |

### Updates available for {N} skill(s)

**{skill-name}** ({author/repo})
- Installed: {date} (commit {SHA})
- Latest: {date} (commit {SHA})
- Changes: {summary of what changed in SKILL.md}
- Security re-audit: {PASS/WARN/FAIL}

Update this skill? (Will re-run security audit before applying)
```

---

## Rollback Confirmation (Phase 8)

```
## Rolled back: {skill-name}

### Removed
- skills/{skill-name}/ ({N} files)
- Entry from skills/SKILLS.md
- Bullet from CLAUDE.md Skills Directory

### Snapshot
Rollback based on: skills/.skill-scout/snapshots/{skill-name}-{timestamp}.json
Snapshot retained for reference.

The skill is no longer installed. To re-install: `/skill-scout {original query}`
```

---

## Watch Report (Phase 7)

```
## Skill Watch: New Results

Checking {N} saved watches...

### "{query-1}" — {M} new skill(s) found since {last check date}

| # | Skill | Source | Stars | Score | Notes |
|---|-------|--------|-------|-------|-------|
| 1 | {name} | {author/repo} | {N} | {N}/100 | {note} |

### "{query-2}" — No new results

All watches checked. Use `/skill-scout --watch` to add a new watch.
```
