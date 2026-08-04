---
name: casa-prep
description: >
  Prepare a web app for a Google CASA / OWASP ASVS security assessment before
  you pay a lab. Scans the codebase for the contradictions that most often
  surface during an assessment (remote third-party code, weak RNG for secrets,
  SSRF on user-supplied URLs, raw HTML sinks, credential logging, missing
  security headers), maps each finding to the public CASA requirement it
  touches, and outputs a prioritized remediation list plus an evidence
  checklist. Use when the user mentions CASA, ADA CASA, Google OAuth
  verification, restricted scopes (gmail.readonly), an OAuth security
  assessment, an annual security reassessment, ASVS readiness, or asks "what do
  I need to fix before a security assessment".
allowed-tools: Read, Grep, Glob, Bash, Write
---

# CASA Prep: get your code ready before you pay for the assessment

## What this is

If your app requests a **restricted** Google OAuth scope (`gmail.readonly` and
friends), Google requires a **CASA security assessment by an authorized lab,
repeated annually**, before your app can leave testing mode. Labs commonly quote
3 to 6 weeks. Most of that elapsed time is not the scan: it is **remediation
round trips**, where the lab finds something, you fix it, they re-check.

This skill removes the reasons to have those round trips. It does the work you
can do for free, before engagement:

1. **Scan the code** for issues that map to public CASA requirements.
2. **Prioritize** them by how likely each is to surface in an assessment.
3. **Point at the evidence** you will be asked to produce for the things a
   scanner cannot check.

**What this is not:** it is not an assessment, does not produce a certification,
and cannot predict a lab's result. Only an authorized lab can assess and attest.
Think of this as the pre-flight check, not the flight.

## Sources

Everything here derives from **public documents only**:

- **App Defense Alliance CASA Specification and Test Guide**:
  <https://github.com/appdefensealliance/ASA-WG> (public repository)
- **OWASP Application Security Verification Standard (ASVS)**: the open
  standard CASA is built on
- **Google's public OAuth verification documentation**

No lab's proprietary questionnaire, portal content, or report is reproduced,
paraphrased, or redistributed here. If you are already engaged with a lab,
their materials are theirs; keep them out of this workflow.

## When to use it

Trigger this skill when the user:

- Mentions CASA, ADA CASA, Tier 2 / AL1, or an OAuth security assessment
- Is preparing for Google OAuth verification with a restricted scope
- Asks "what do I need to fix before a security assessment"
- Is facing an **annual reassessment** (CASA recertifies every year)
- Wants an ASVS-oriented readiness check on a web application

## How to run it

### Step 1. Scan

```bash
python skills/casa-prep/scripts/casa_scan.py <path-to-repo>
```

Useful flags:

| Flag | Effect |
|---|---|
| `--json` | machine-readable, uncapped output for further processing |
| `--category N` | only CASA category N (1 Authentication, 2 Session, 3 Access Control, 4 Communications, 5 Data Validation, 6 Configuration) |
| `--quiet` | omit code excerpts, just locations |

Exit code is `1` when any HIGH finding exists, so it drops into CI.

### Step 2. Triage, do not trust

The scan is **heuristic**. Read every hit before acting. Three outcomes:

- **Real defect** → fix it now, before engaging a lab.
- **False positive** → note why, so you do not re-litigate it later.
- **True but intentional** → this is the important category. It is not a
  problem to fix, it is an *answer to prepare*. Example: `dangerouslySetInnerHTML`
  feeding application-controlled JSON-LD is fine, but you must be able to
  enumerate every sink and say exactly what feeds it.

Findings marked as a **surface to enumerate** (browser storage, cookies,
uploads, admin routes, third-party scripts) are inventory tasks, not bugs.
Assessors ask "list them all"; the scan gives you the list.

### Step 3. Work the evidence checklist

Read `references/evidence-checklist.md`. Roughly half of any assessment is
things no scanner can see: key management, backups, audit logging, data
classification, TLS configuration. Prepare those in parallel.

### Step 4. Re-scan, then engage the lab

Re-run until HIGH is empty and every remaining finding has a written answer.
*Then* engage an authorized lab. You will arrive with a clean scan and your
evidence already assembled.

## The principle that matters most

> **A questionnaire answer is a claim about your code. Verify it against the
> code before you submit it.**

The expensive failure mode is not having a vulnerability. It is **asserting the
absence of something that is actually present**. Answering "we load no
third-party scripts" while an analytics tag sits in your root layout, or "no
feature fetches a user-supplied URL" while an import feature does exactly that.
An assessor's authenticated scan finds the contradiction, and you have both a
finding and a credibility problem.

So: for every claim you plan to make, grep for the thing you are claiming is
absent. That is what this scanner automates.

## Answering honestly beats answering perfectly

You will not satisfy every requirement, and you do not need to. A "No" with
real compensating controls, written out plainly, is stronger than a stretched
"Yes" that an assessor can disprove.

Good pattern for a "No":

> Control X is not implemented. Compensating controls: [specific, verifiable
> facts about your architecture that reduce the risk]. [Planned remediation, if
> any.]

Common legitimately-"No" items for small teams: antivirus scanning on uploads,
a dedicated HSM/KMS for application key material, per-record read-access audit
trails. Each is answerable with honest compensating controls.

But when a gap is **cheap to close, just close it** and answer "Yes". Raising a
password minimum, shortening an OTP expiry, enabling session termination on
password change, adding a second factor to an admin route: these are hours of
work, not weeks, and each converts a weak answer into a strong one.

## Practical notes that save time

- **Give the lab a dedicated test account**, never the one you gave Google. An
  authenticated scanner clicks every button it can reach, including "delete
  account".
- **Set spend caps on paid APIs first.** A scanner fuzzing endpoints that call
  an LLM or other metered API is a billing event.
- **Over-explain in every free-text field.** Note that 429s are rate limiting
  rather than errors; say which subdomains are out of scope. Every ambiguity
  you leave becomes an email round trip.
- **Preempt confusing evidence.** If a TLS report shows something odd that is
  actually normal for your platform, explain it in one sentence when you attach
  it rather than waiting to be asked.
- **Write it all down.** CASA recertifies annually. Notes from this year turn
  next year's assessment into a re-run instead of a rediscovery.

## Output

Produce a prioritized remediation plan, grouped HIGH → MEDIUM → INFO, where
each item states: what was found, where, which CASA category it touches, and
the concrete fix or the answer to prepare. Include the inventory lists verbatim
so the user can classify each entry.

Do **not** produce a filled-in questionnaire. The user must write their own
answers about their own system: that is both the honest path and the one that
survives an assessor's follow-up questions.
