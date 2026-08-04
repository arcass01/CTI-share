#!/usr/bin/env python3
"""
casa_scan.py: pre-assessment code scan for Google CASA / OWASP ASVS readiness.

Finds the contradictions between what a security questionnaire *claims* and what
the code actually does. Every check maps to a requirement in the public App
Defense Alliance CASA Specification (categories 1-6) and its OWASP ASVS parents.

This is a PREPARATION aid, not an assessment. It does not issue, replace, or
predict any lab result. Run it, fix what it finds, then engage an authorized
lab. Findings are heuristic: confirm each one by reading the code.

Usage:
    python casa_scan.py [PATH] [--json] [--category N] [--quiet]

    PATH          repo root to scan (default: current directory)
    --json        machine-readable output (includes every hit, uncapped)
    --category N  only run checks for CASA category N (1-6)
    --quiet       suppress per-finding code excerpts

Exit codes: 0 = no HIGH findings, 1 = at least one HIGH finding.
No third-party dependencies. Python 3.8+.
"""

import argparse
import json
import os
import re
import sys

SKIP_DIRS = {
    ".git", "node_modules", "dist", "build", "out", ".next", ".nuxt", "vendor",
    "__pycache__", ".venv", "venv", "env", "coverage", ".turbo", ".cache",
    "target", "bin", "obj", ".terraform", "Pods", ".serverless", "migrations",
}
SKIP_EXTS = {
    ".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg", ".ico", ".pdf", ".zip",
    ".gz", ".tar", ".mp4", ".mov", ".woff", ".woff2", ".ttf", ".eot", ".lock",
    ".map", ".bin", ".wasm", ".jar", ".class",
}
CODE_EXTS = {
    ".js", ".jsx", ".ts", ".tsx", ".mjs", ".cjs", ".vue", ".svelte", ".astro",
    ".py", ".rb", ".php", ".go", ".java", ".kt", ".cs", ".rs", ".ex", ".exs",
    ".html", ".htm", ".css", ".scss", ".sass", ".less", ".sql", ".json",
    ".yml", ".yaml", ".toml", ".sh", ".tf", ".env",
}
TEST_HINTS = ("test", "spec", "__tests__", "fixture", "mock", "e2e", "stories",
              "example", "sample", "docs/")

HIGH, MEDIUM, LOW, INFO = "HIGH", "MEDIUM", "LOW", "INFO"
ISSUE, INVENTORY, ABSENCE = "issue", "inventory", "absence"

COMMENT_RE = re.compile(r"^\s*(//|/\*|\*(?!/)|#(?!!)|<!--|--\s)")

# A security tool must never print secrets. Report output gets pasted into
# tickets, chat threads, and CI logs, so every excerpt is redacted before it
# leaves this process.
SECRET_KEY_RE = re.compile(
    r"([A-Za-z0-9_.\-]*(?:KEY|TOKEN|SECRET|PASSWORD|PASSWD|CREDENTIAL|PRIVATE|"
    r"DSN|SALT|SIGNATURE|CERT)[A-Za-z0-9_.\-]*\s*[=:]\s*)(['\"]?)([^'\"\s,;{}]{4,})",
    re.IGNORECASE)
ENV_ASSIGN_RE = re.compile(r"^(\s*[A-Za-z_][A-Za-z0-9_]*\s*=\s*)(.+)$")
REDACTED = "<redacted>"


def redact_excerpt(text, is_env=False):
    """Mask secret-looking values so report output is safe to share."""
    if is_env:
        # Every value in an environment file is potentially a credential.
        return ENV_ASSIGN_RE.sub(lambda m: m.group(1) + REDACTED, text)
    return SECRET_KEY_RE.sub(lambda m: m.group(1) + m.group(2) + REDACTED, text)


class Check:
    """
    One heuristic.

    mode:
      issue     - each match is its own finding (a defect to fix)
      inventory - all matches collapse into ONE finding listing locations
                  (a surface you must be able to enumerate and classify)
      absence   - reported only when the pattern is NOT found project-wide
    """

    def __init__(self, cid, category, casa_ref, title, severity, pattern,
                 remediation, exclude=None, exts=None, mode=ISSUE,
                 scan_comments=False, note=None, dedupe_by_file=False):
        self.cid = cid
        self.category = category
        self.casa_ref = casa_ref
        self.title = title
        self.severity = severity
        self.pattern = re.compile(pattern, re.IGNORECASE)
        self.exclude = re.compile(exclude, re.IGNORECASE) if exclude else None
        self.remediation = remediation
        self.exts = exts
        self.mode = mode
        self.scan_comments = scan_comments
        self.note = note
        self.dedupe_by_file = dedupe_by_file


# ---------------------------------------------------------------------------
# Checks. Category numbers follow the public ADA CASA Specification grouping:
#   1 Authentication · 2 Session Management · 3 Access Control
#   4 Communications · 5 Data Validation     · 6 Configuration
# Patterns are deliberately conservative: a prep tool people learn to ignore
# is worse than no tool. Prefer a missed hit over a wall of false positives.
# ---------------------------------------------------------------------------
CHECKS = [
    # --- 1. Authentication ---------------------------------------------------
    Check(
        "AUTH-WEAK-PASSWORD-MIN", 1, "CASA 1.1.x / ASVS 2.1.1",
        "Password minimum length below 12 characters",
        MEDIUM,
        r"(minLength|min_length|minimum_length|MIN_PASSWORD)\s*[=:]\s*[\"']?([1-9]|1[01])\b",
        "ASVS requires user-set passwords of at least 12 characters. Raise it "
        "in BOTH the client form and the server/identity-provider setting, or "
        "the control is client-side only (see category 3).",
    ),
    Check(
        "AUTH-WEAK-RNG-SECRET", 1, "CASA 1.3.3 / ASVS 2.6.2, 3.2.2",
        "Non-cryptographic RNG generating a security-relevant value",
        HIGH,
        r"(Math\.random|random\.random\(|mt_rand|\brand\(\))"
        r"[^\n]{0,100}\b(token|secret|code|key|otp|nonce|salt|password|invite)\b"
        r"|\b(token|secret|code|otp|nonce|salt|password|invite)\b"
        r"[^\n]{0,80}(Math\.random|random\.random\(|mt_rand|\brand\(\))",
        "Use a CSPRNG: crypto.randomBytes / randomInt / randomUUID (Node), "
        "secrets (Python), crypto/rand (Go), SecureRandom (Java), "
        "gen_random_bytes (Postgres). Math.random is predictable from prior "
        "outputs and must never generate a token, code, or identifier. "
        "Non-security uses (retry jitter, animation, sampling) are fine.",
        exclude=r"(randomBytes|randomInt|randomUUID|secrets\.|SecureRandom|"
                r"gen_random|crypto/rand|jitter|backoff|delay)",
    ),
    Check(
        "AUTH-HARDCODED-CREDENTIAL", 1, "CASA 1.2.1 / ASVS 2.10.4",
        "Possible hardcoded credential",
        HIGH,
        r"\b(password|passwd|secret|api[_-]?key|access[_-]?token|private[_-]?key)\b"
        r"\s*[=:]\s*[\"'][^\"'\s${}<>]{12,}[\"']",
        "Move to environment variables or a secrets manager. Never commit a "
        "literal credential; rotate anything that has ever been committed.",
        exclude=r"(process\.env|os\.environ|getenv|import\.meta\.env|\$\{|<%|"
                r"placeholder|example|changeme|your[_-]|xxx|\*\*\*|redacted|"
                r"dummy|sample|fake|null|undefined|\.\.\.|TODO)",
    ),

    # --- 2. Session Management ----------------------------------------------
    Check(
        "SESS-CREDENTIAL-IN-URL", 2, "CASA 2.1.1 / ASVS 3.1.1",
        "Long-lived credential passed in a URL query string",
        HIGH,
        r"[?&](api[_-]?key|apikey|access[_-]?token|auth[_-]?token|"
        r"session[_-]?token|refresh[_-]?token|password|secret|bearer)=",
        "Move the credential to an Authorization header or a cookie. URLs leak "
        "into server logs, Referer headers, browser history, and analytics. "
        "One-time links delivered by email (invite, password reset, magic link) "
        "are the accepted exception, provided the token is single-use and "
        "short-lived.",
    ),
    Check(
        "SESS-COOKIE-SURFACE", 2, "CASA 2.3.1-2.3.2 / ASVS 3.4.1-3.4.3",
        "Cookie writes to review for Secure / HttpOnly / SameSite",
        INFO,
        r"(set[_-]?cookie|cookies?\.set|res\.cookie|response\.set_cookie)\s*\(",
        "Session cookies need Secure + HttpOnly + SameSite. If your auth SDK "
        "deliberately uses browser-readable cookies (common with client-side "
        "SDKs), that is answerable: state it as an architectural constraint and "
        "list the compensating controls (strict CSP, no untrusted HTML "
        "rendering, short token lifetime, server-side revocation on logout, "
        "HTTPS + HSTS).",
        mode=INVENTORY,
    ),

    # --- 3. Access Control ---------------------------------------------------
    Check(
        "AC-CLIENT-SIDE-ONLY", 3, "CASA 3.1.1 / ASVS 1.4.1, 4.1.1",
        "Role or entitlement compared client-side",
        MEDIUM,
        r"\b(isAdmin|is_admin|userRole|user_role|hasRole|plan_?tier|"
        r"subscription_?status)\b\s*[=!]==?\s*[\"'](admin|pro|premium|paid|owner|active)[\"']",
        "Client-side conditionals may hide UI, but every corresponding "
        "operation must be re-authorized server-side, ideally with row-level "
        "security in the database too. Calling the API directly must not grant "
        "access.",
    ),
    Check(
        "AC-ADMIN-SURFACE", 3, "CASA 3.3.1 / ASVS 2.2.4",
        "Administrative surface (confirm MFA is enforced server-side)",
        INFO,
        r"(['\"/]admin[/'\"]|ADMIN_EMAILS|isAdminEmail|admin_required|"
        r"@admin_only|requireAdmin)",
        "CASA expects MFA on administrative interfaces. Enforce a second factor "
        "and require the elevated assurance level in EVERY admin route "
        "server-side, not just in the UI. If your admin surface is genuinely "
        "low-privilege (no customer data, no user administration, no "
        "impersonation), scoped compensating controls are defensible, but say "
        "so explicitly and describe the surface.",
        mode=INVENTORY,
    ),

    # --- 4. Communications ---------------------------------------------------
    Check(
        "COMM-TLS-VERIFY-DISABLED", 4, "CASA 4.1.1-4.1.2 / ASVS 9.2.1",
        "TLS certificate validation disabled",
        HIGH,
        r"(NODE_TLS_REJECT_UNAUTHORIZED\s*[=:]\s*[\"']?0|"
        r"rejectUnauthorized\s*:\s*false|verify\s*=\s*False|"
        r"InsecureSkipVerify\s*:\s*true|SSL_VERIFYPEER\s*,\s*(0|false))",
        "Never disable certificate validation. If you must trust a private CA, "
        "pin that specific CA instead of turning verification off.",
    ),

    # --- 5. Data Validation & Sanitization -----------------------------------
    Check(
        "DV-DEPRECATED-CLIENT-TECH", 5, "CASA 5.x / ASVS 1.14.6",
        "Deprecated or unsupported client-side technology",
        HIGH,
        r"(\.swf\b|shockwave|silverlight|activex|classid\s*=|<applet\b|"
        r"application/x-p?nacl|\.xap\b|<embed\s|<object\s)",
        "Remove Flash, Shockwave, ActiveX, Silverlight, NaCl, Java applets, and "
        "plugin <embed>/<object> containers. Questionnaires ask about these by "
        "name.",
    ),
    Check(
        "DV-REMOTE-CODE-LOAD", 5, "CASA 6.x / ASVS 14.2.3",
        "Third-party script, stylesheet, or font loaded at runtime",
        MEDIUM,
        r"(<script[^>]+src\s*=\s*[\"']https?://|<link[^>]+href\s*=\s*[\"']https?://|"
        r"@import\s+url\(\s*[\"']?https?://)",
        "Questionnaires ask whether you load code from untrusted sources; every "
        "remote <script>, CDN stylesheet, and webfont @import is a 'yes'. "
        "Self-host what you can (bundle fonts at build time, proxy analytics "
        "through your own domain). For anything you keep: add Subresource "
        "Integrity where the vendor publishes a stable hash, allowlist the host "
        "in a script-src CSP as the compensating control, and make sure your "
        "written answer discloses it rather than claiming 'none'.",
        mode=INVENTORY,
    ),
    Check(
        "DV-DYNAMIC-CODE-EXEC", 5, "CASA 5.1.3 / ASVS 5.2.4",
        "Dynamic code execution (eval and relatives)",
        HIGH,
        r"(\beval\(|\bnew\s+Function\s*\(|setTimeout\s*\(\s*[\"'`]|"
        r"setInterval\s*\(\s*[\"'`])",
        "Remove eval / new Function / string-argument timers. If dynamic "
        "execution is truly unavoidable, sandbox it and never interpolate user "
        "input into it.",
        exclude=r"(evaluation|\beval\s+\(|//.*eval|\beval\b[^(])",
    ),
    Check(
        "DV-SSRF-USER-URL", 5, "CASA 5.1.5 / ASVS 5.2.6, 12.6.1",
        "Server-side fetch of a URL that may be user-supplied",
        HIGH,
        r"\b(fetch|axios|requests\.(get|post)|urlopen|http\.Get|"
        r"file_get_contents|curl_exec)\s*\(\s*"
        r"(url|uri|link|endpoint|target|webhook|callback|src_url|image_url|"
        r"req\.body|request\.body|params\.|body\.)",
        "If any user-supplied URL reaches a server-side fetch you need a real "
        "SSRF guard: allowlist http/https schemes only; block private, "
        "loopback, link-local and reserved IP ranges (including the "
        "169.254.169.254 cloud-metadata address); resolve the hostname and "
        "re-check the RESOLVED address; and follow redirects manually so every "
        "hop is re-validated. Syntax validation alone (new URL()) is NOT a "
        "control. Where the value is a fixed provider host, say so.",
        note="Confirm the URL is user-controlled and not a constant or an "
             "internally-generated storage URL.",
    ),
    Check(
        "DV-XSS-RAW-HTML", 5, "CASA 5.1.7 / ASVS 5.3.3",
        "Raw HTML injection sink",
        HIGH,
        r"(dangerouslySetInnerHTML|\.innerHTML\s*=|\.outerHTML\s*=|\bv-html\b|"
        r"mark_safe\(|@Html\.Raw|\|\s*safe\s*[}%])",
        "Render untrusted content as text or Markdown, never raw HTML. Where "
        "the value is genuinely application-controlled (JSON-LD structured "
        "data, for example) it is fine to keep, but you must be able to name "
        "every sink and say exactly what feeds it. Watch for user-supplied "
        "values reaching a JSON-LD block: a string containing </script> can "
        "still break out.",
        mode=INVENTORY,
    ),
    Check(
        "DV-SQL-CONCAT", 5, "CASA 5.1.8 / ASVS 5.3.4",
        "SQL query assembled by concatenation or interpolation",
        HIGH,
        r"[\"'`][^\"'`\n]{0,80}\b(SELECT\s+[\w*(]|INSERT\s+INTO\s+\w|"
        r"UPDATE\s+\w+\s+SET|DELETE\s+FROM\s+\w)\b[^\n]{0,140}"
        r"(\+\s*[a-z_$]|\$\{|\.format\(|%\s*\(|\bf[\"'])",
        "Use parameterized queries or ORM bindings; never concatenate user "
        "input into SQL. Values interpolated into LIKE/pattern filters need "
        "escaping as well.",
    ),
    Check(
        "DV-OPEN-REDIRECT", 5, "CASA 5.1.2 / ASVS 5.1.5",
        "Redirect target read from a request parameter",
        MEDIUM,
        r"(redirect|Location)[^\n]{0,50}"
        r"(searchParams\.get|req\.query|request\.args|params\[)"
        r"[^\n]{0,30}[\"'](redirect|next|return|returnTo|url|continue|dest)",
        "Constrain redirects to same-origin relative paths via a shared "
        "validator that rejects absolute URLs, protocol-relative '//' values, "
        "and backslash-prefixed payloads. Allowlist if you must leave the "
        "origin.",
    ),
    Check(
        "DV-UPLOAD-SURFACE", 5, "CASA 5.2.1 / ASVS 12.1.1, 12.2.1",
        "File upload handling (confirm type and size limits)",
        INFO,
        r"(multer|formidable|busboy|multipart/form-data|request\.files|"
        r"MultipartFile|\.upload\()",
        "Allowlist expected MIME types AND extensions, cap file size, store "
        "outside the web root, and never execute uploads. If you do not run "
        "antivirus scanning, that is answerable with compensating controls: "
        "uploads private to the uploader, never served to other users, parsed "
        "only for text extraction.",
        mode=INVENTORY,
    ),

    # --- 6. Configuration ----------------------------------------------------
    Check(
        "CFG-COMMITTED-ENV", 6, "CASA 6.7.1 / ASVS 14.1.3, 2.10.4",
        "Environment file present in the scanned tree",
        HIGH,
        r"^\s*[A-Z][A-Z0-9_]{3,}\s*=\s*\S",
        "Never commit .env files. Confirm each is gitignored (git check-ignore "
        "-v <file>) and untracked (git ls-files <file>); if one was ever "
        "committed, rotate every value in it and scrub the history.",
        exts={".env"},
        mode=INVENTORY,
        dedupe_by_file=True,
    ),
    Check(
        "CFG-DEBUG-ENABLED", 6, "CASA 6.2.1 / ASVS 14.3.2",
        "Debug mode possibly enabled",
        MEDIUM,
        r"(\bDEBUG\s*[=:]\s*(True|true|1)\b|app\.debug\s*=\s*True|"
        r"display_errors\s*[=:]\s*(On|1)\b)",
        "Disable debug and verbose errors in production. Return generic error "
        "responses to clients and send detail to server-side logs only.",
        exclude=r"(\.example|\.sample|README|docker-compose\.(dev|local)|"
                r"\.dev\.|development)",
    ),
    Check(
        "CFG-CREDENTIAL-LOGGING", 6, "CASA 6.5.1 / ASVS 7.1.1",
        "Credential or token possibly written to logs",
        HIGH,
        r"(console\.(log|info|warn|error|debug)|print\(|printf|"
        r"logger?\.(info|debug|warn|error))\s*\([^\n)]{0,80}\b"
        r"(password|passwd|secret|api[_-]?key|access[_-]?token|refresh[_-]?token|"
        r"authorization|credit[_-]?card|ssn)\b",
        "Never log credentials, tokens, or payment details. Log explicit "
        "purpose-built fields instead of dumping whole request or response "
        "objects. Hash any client identifier you must retain (such as an IP).",
        exclude=r"(redact|mask|scrub|sanitiz|\*\*\*|hasPassword|password_?set|"
                r"missing|invalid|required|error\.message)",
    ),
    Check(
        "CFG-BROWSER-STORAGE", 6, "CASA 6.6.1 / ASVS 3.4.5, 8.2.2",
        "Browser storage writes (confirm every value is non-sensitive)",
        INFO,
        r"(localStorage\.setItem|sessionStorage\.setItem|indexedDB\.open)",
        "Enumerate every write and classify each one. No credentials, personal "
        "data, message content, or provider API keys in browser storage. "
        "UI-state flags and anonymous non-account-bound identifiers are fine, "
        "but you must be able to list them all when asked.",
        mode=INVENTORY,
    ),
    Check(
        "CFG-MISSING-SECURITY-HEADERS", 6, "CASA 6.x / ASVS 14.4.x",
        "No security headers configured anywhere in the project",
        MEDIUM,
        r"(Strict-Transport-Security|X-Content-Type-Options|X-Frame-Options|"
        r"Content-Security-Policy|Referrer-Policy|Permissions-Policy)",
        "Set HSTS, X-Content-Type-Options: nosniff, frame denial "
        "(X-Frame-Options plus CSP frame-ancestors), Referrer-Policy, and "
        "Permissions-Policy. A script-src CSP is also the compensating control "
        "for any third-party script you keep.",
        mode=ABSENCE,
    ),
]

SEVERITY_ORDER = {HIGH: 0, MEDIUM: 1, LOW: 2, INFO: 3}
CATEGORY_NAMES = {
    1: "Authentication",
    2: "Session Management",
    3: "Access Control",
    4: "Communications",
    5: "Data Validation & Sanitization",
    6: "Configuration",
}
MAX_LOCATIONS_SHOWN = 12


def iter_files(root):
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames
                       if d not in SKIP_DIRS and not d.startswith(".")]
        for name in filenames:
            path = os.path.join(dirpath, name)
            ext = ".env" if name.startswith(".env") else os.path.splitext(name)[1].lower()
            if ext in SKIP_EXTS or ext not in CODE_EXTS:
                continue
            if name.endswith((".min.js", ".min.css", "-lock.json", ".lock")):
                continue
            # Never scan this scanner: its own pattern strings contain the very
            # constructs it looks for, so it would flag itself in any repo that
            # vendors it.
            if name == os.path.basename(__file__):
                continue
            try:
                if os.path.getsize(path) > 2_000_000:
                    continue
            except OSError:
                continue
            yield path, ext


def is_test_path(path):
    lowered = path.replace("\\", "/").lower()
    return any(hint in lowered for hint in TEST_HINTS)


def scan(root, only_category=None):
    active = [c for c in CHECKS
              if only_category is None or c.category == only_category]
    issues = []
    grouped = {c.cid: [] for c in active if c.mode == INVENTORY}
    absence_seen = {c.cid: False for c in active if c.mode == ABSENCE}
    files_scanned = 0

    for path, ext in iter_files(root):
        try:
            with open(path, "r", encoding="utf-8", errors="ignore") as fh:
                lines = fh.readlines()
        except OSError:
            continue
        files_scanned += 1
        rel = os.path.relpath(path, root).replace("\\", "/")
        test_file = is_test_path(rel)

        for check in active:
            if check.exts and ext not in check.exts:
                continue
            if test_file and check.mode != ABSENCE:
                continue

            for lineno, line in enumerate(lines, 1):
                if len(line) > 800:
                    continue
                if not check.scan_comments and COMMENT_RE.match(line):
                    continue
                if not check.pattern.search(line):
                    continue
                if check.exclude and check.exclude.search(line):
                    continue

                if check.mode == ABSENCE:
                    absence_seen[check.cid] = True
                    break
                loc = {"file": rel, "line": lineno,
                       "excerpt": redact_excerpt(line.strip()[:170],
                                                 is_env=(ext == ".env"))}
                if check.mode == INVENTORY:
                    grouped[check.cid].append(loc)
                else:
                    issues.append({"check": check, "locations": [loc]})

    findings = []
    for item in issues:
        findings.append(_finding(item["check"], item["locations"]))
    for check in active:
        if check.mode == INVENTORY and grouped.get(check.cid):
            locs = grouped[check.cid]
            if check.dedupe_by_file:
                seen, unique = set(), []
                for loc in locs:
                    if loc['file'] in seen:
                        continue
                    seen.add(loc['file'])
                    unique.append({'file': loc['file'], 'line': 0,
                                   'excerpt': ''})
                locs = unique
            findings.append(_finding(check, locs))
        if check.mode == ABSENCE and not absence_seen.get(check.cid, True):
            findings.append(_finding(check, [{
                "file": "(project-wide)", "line": 0,
                "excerpt": "pattern not found anywhere in the scanned tree"}]))

    findings.sort(key=lambda f: (SEVERITY_ORDER[f["severity"]],
                                 f["category"], f["id"],
                                 f["locations"][0]["file"]))
    return findings, files_scanned


def _finding(check, locations):
    return {
        "id": check.cid,
        "category": check.category,
        "category_name": CATEGORY_NAMES[check.category],
        "casa_ref": check.casa_ref,
        "title": check.title,
        "severity": check.severity,
        "mode": check.mode,
        "remediation": check.remediation,
        "note": check.note,
        "occurrences": len(locations),
        "locations": locations,
    }


def render(findings, files_scanned, root, quiet=False):
    totals = {}
    for f in findings:
        totals[f["severity"]] = totals.get(f["severity"], 0) + 1

    out = ["=" * 78, "CASA / ASVS PRE-ASSESSMENT SCAN", "=" * 78,
           f"Scanned : {files_scanned} files under {os.path.abspath(root)}",
           "Findings: " + ", ".join(
               f"{totals.get(s, 0)} {s}" for s in (HIGH, MEDIUM, LOW, INFO)),
           "",
           "Heuristic results, not an assessment. Confirm each finding by",
           "reading the code. Fix what is real BEFORE you engage a lab.",
           ""]

    printed = set()
    for f in findings:
        key = f["id"]
        show_header = key not in printed
        printed.add(key)
        if show_header:
            out.append("-" * 78)
            out.append(f"[{f['severity']}] {f['title']}")
            out.append(f"  Category {f['category']}: {f['category_name']}  |  {f['casa_ref']}")
            if f["mode"] == INVENTORY:
                out.append(f"  Surface to enumerate and classify ({f['occurrences']} location(s)).")
            out.append(f"  Fix: {f['remediation']}")
            if f["note"]:
                out.append(f"  Note: {f['note']}")
            out.append("")
        for loc in f["locations"][:MAX_LOCATIONS_SHOWN]:
            where = f"{loc['file']}:{loc['line']}" if loc["line"] else loc["file"]
            out.append(f"    {where}")
            if not quiet and loc["excerpt"]:
                out.append(f"        {loc['excerpt']}")
        extra = f["occurrences"] - MAX_LOCATIONS_SHOWN
        if extra > 0:
            out.append(f"    ... and {extra} more (use --json for the full list)")

    out.append("")
    out.append("=" * 78)
    if totals.get(HIGH):
        out.append(f"{totals[HIGH]} HIGH finding(s). Resolve these first: they are the ones")
        out.append("most likely to contradict a questionnaire answer or surface in an")
        out.append("authenticated scan.")
    else:
        out.append("No HIGH findings. Work through the MEDIUM and INFO items, then use")
        out.append("references/evidence-checklist.md for the answers a scanner cannot")
        out.append("check: policies, key management, backups, and audit logging.")
    out.append("=" * 78)
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser(description="CASA/ASVS pre-assessment scan")
    ap.add_argument("path", nargs="?", default=".")
    ap.add_argument("--json", action="store_true", dest="as_json")
    ap.add_argument("--category", type=int, choices=range(1, 7))
    ap.add_argument("--quiet", action="store_true")
    args = ap.parse_args()

    if not os.path.isdir(args.path):
        print(f"error: {args.path} is not a directory", file=sys.stderr)
        return 2

    findings, files_scanned = scan(args.path, args.category)

    if args.as_json:
        print(json.dumps({
            "scanned_files": files_scanned,
            "root": os.path.abspath(args.path),
            "disclaimer": "Heuristic preparation aid. Not an assessment; does "
                          "not replace or predict an authorized lab result.",
            "findings": findings,
        }, indent=2))
    else:
        print(render(findings, files_scanned, args.path, args.quiet))

    return 1 if any(f["severity"] == HIGH for f in findings) else 0


if __name__ == "__main__":
    sys.exit(main())
