# CASA Prep

A Claude Code skill that gets a web app ready for a **Google CASA / OWASP ASVS
security assessment** before you pay a lab.

If your app requests a restricted Google OAuth scope (`gmail.readonly` and
friends), Google requires a CASA assessment from an authorized lab, repeated
annually, before your app can serve users outside testing mode. Labs quote 3 to
6 weeks. Most of that is not scanning: it is **remediation round trips**. This
skill exists to remove the reasons to have them.

## What it does

1. **Scans your codebase** for the issues most likely to surface in an
   assessment, each mapped to the public CASA requirement it touches.
2. **Prioritizes** findings HIGH → MEDIUM → INFO, with a concrete fix for each.
3. **Enumerates the surfaces** you will be asked to list (browser storage,
   cookies, uploads, admin routes, third-party scripts).
4. **Points at the evidence** you need for the roughly half of an assessment
   that no scanner can check.

It does **not** produce a filled-in questionnaire. You write your own answers
about your own system: that is the honest path, and the one that survives an
assessor's follow-up questions.

## Quick start

```bash
# scan a repo
python scripts/casa_scan.py /path/to/your/repo

# just one CASA category (1-6)
python scripts/casa_scan.py /path/to/repo --category 5

# machine-readable, uncapped
python scripts/casa_scan.py /path/to/repo --json

# CI: exits 1 when any HIGH finding exists
python scripts/casa_scan.py . --quiet
```

No dependencies beyond Python 3.8+ standard library.

## Files

| Path | What it is |
|---|---|
| `SKILL.md` | The skill definition and workflow |
| `scripts/casa_scan.py` | The scanner (~20 checks across the 6 CASA categories) |
| `references/casa-requirements.md` | What each category asks for, what to check, common traps |
| `references/evidence-checklist.md` | The written/screenshot evidence to assemble |

## What it checks

Across the six public CASA categories:

- **Authentication**: password minimums, non-cryptographic RNG generating
  secrets, hardcoded credentials
- **Session Management**: credentials in URLs, cookie attribute surfaces
- **Access Control**: client-side-only authorization, administrative surfaces
  needing MFA
- **Communications**: disabled TLS verification
- **Data Validation**: deprecated client tech (Flash/ActiveX/Silverlight),
  remote third-party code loading, `eval`, **SSRF on user-supplied URLs**, raw
  HTML sinks, SQL concatenation, open redirects, upload surfaces
- **Configuration**: committed env files, debug mode, credential logging,
  browser storage, missing security headers

The scanner is deliberately **conservative**. A prep tool people learn to
ignore is worse than no tool, so it prefers a missed hit over a wall of false
positives. Everything it reports still needs a human to confirm.

## The principle behind it

> **A questionnaire answer is a claim about your code. Verify it against the
> code before you submit it.**

The expensive failure is not having a vulnerability. It is *asserting the
absence of something that is actually present*. "We load no third-party
scripts" while an analytics tag sits in your layout. "No feature fetches a
user-supplied URL" while your import feature does exactly that. An
authenticated scan finds the contradiction, and now you have a finding **and** a
credibility problem.

For every claim you plan to make, grep for the thing you say is absent. That is
what this automates.

## Scope and honesty

- **This is preparation, not assessment.** It does not issue, replace, or
  predict any lab result. Only an authorized lab can assess and attest.
- **Sources are public only:** the App Defense Alliance CASA Specification and
  Test Guide (<https://github.com/appdefensealliance/ASA-WG>), OWASP ASVS, and
  Google's public OAuth verification documentation.
- **No lab's proprietary material** (questionnaires, portal content, reports,
  branding) is reproduced or redistributed here. If you are engaged with a
  lab, their materials are theirs; keep them out of this workflow.
- Nothing here is legal advice or a compliance guarantee.

## Related

Run this alongside your normal security review, not instead of it. The
scanner finds a specific class of problem: the gap between what you would
*claim* and what the code *does*. It is not a substitute for threat modelling,
dependency management, or a real penetration test.
