# Evidence checklist

Roughly half of a security assessment is things no scanner can see. Assessors
ask for written descriptions, code snippets, screenshots, and third-party scan
output. Prepare these in parallel with your remediation work and you remove the
slowest part of the process: waiting on you.

Source for the evidence *types*: the public ADA CASA Test Guide
(<https://github.com/appdefensealliance/ASA-WG>). The specifics below are
practical guidance, not a reproduction of any lab's forms.

---

## Assemble these once, reuse them annually

### Architecture and data flow
- [ ] One page describing **trust boundaries**: browser to app, app to
      database/storage, app to each third-party API. Name what crosses each.
- [ ] A **data-flow narrative** for your most sensitive data: where it enters,
      what transforms it, where it is stored, who can read it, when it is
      deleted.
- [ ] A **data classification** table: which data is most sensitive, which is
      personal, which is operational, and what protection each level gets.
- [ ] Inventory of **third-party processors** (each API you send data to), and
      confirmation your privacy policy discloses them.

### Authentication and sessions
- [ ] Written description of your password policy and where each rule is
      enforced (client, server, identity provider).
- [ ] Screenshots: signup form showing the length requirement, password-reset
      email, the "set new password" screen.
- [ ] Statement of how passwords are hashed. If a provider does it, name the
      algorithm and say the application never sees raw passwords.
- [ ] The actual configured values for OTP/recovery-link expiry and session
      lifetime (screenshot the setting, do not quote the default).
- [ ] Code snippet of your logout path showing server-side revocation.

### Access control
- [ ] Description of your authorization layers, with a code snippet per layer
      (request-level gate, per-route check, database-level ownership rule).
- [ ] An example ownership policy (row-level security or equivalent).
- [ ] List of endpoints that accept a client-supplied identifier, and how each
      is scoped to the owner.
- [ ] Description of your administrative surface: what it can and cannot do,
      who can reach it, and how MFA is enforced on it.

### Communications
- [ ] **Third-party TLS scan export** (Qualys SSL Labs or equivalent). Run it
      early; if your host blocks the scanner, find an alternative before it is
      needed.
- [ ] Note explaining anything odd in that report that is normal for your
      platform (fallback certificates, revocation mechanism).
- [ ] Statement that certificate validation is never disabled, plus the search
      confirming it.

### Data validation
- [ ] Description of your input-validation approach, with a schema example.
- [ ] Description of output encoding, and an enumeration of every raw-HTML sink
      with what feeds it.
- [ ] Upload handling: the allowlist, the size cap, where files are stored, and
      whether they are ever served to other users.
- [ ] If you fetch user-supplied URLs: the SSRF guard, its tests, and where it
      is enforced.

### Configuration
- [ ] Dependency audit output showing no unresolved high-severity issues.
- [ ] Your security-headers configuration.
- [ ] Description of secrets management: where secrets live, who can access
      them, and confirmation they are not in source control.
- [ ] Description of logging: what is captured, what is deliberately excluded,
      how long it is retained.
- [ ] Deployment and recovery: how the app is built and deployed, how you would
      restore it, where backups live.
- [ ] DNS inventory confirming no dangling records.

---

## Encryption evidence (expect to be asked)

If you store user data obtained from a third-party platform, expect a specific
request for proof of encryption. Have ready:

- [ ] A short written summary: the algorithm, key length, mode, where the key
      lives, and how it is rotated.
- [ ] A **code screenshot** of the encryption function showing the algorithm,
      a per-record random IV, and the authentication tag.
- [ ] A **database screenshot** showing the encrypted columns as unreadable
      ciphertext. **Redact user identifiers and email addresses** before
      sharing: use a test account's row where possible. Do not disclose other
      customers' personal data in order to prove a control.
- [ ] A statement covering platform-level at-rest encryption underneath your
      application-level encryption.

---

## Test account for the assessment

- [ ] Provision a **dedicated account** for the lab, separate from any account
      given to the platform reviewer. An authenticated scanner clicks every
      button it finds, including destructive ones.
- [ ] Pre-provision it past any paywall or onboarding gate so the scanner
      reaches the whole authenticated surface.
- [ ] Verify it still lands where you expect right before the scan, especially
      if you have recently changed onboarding.
- [ ] Set **spend caps** on metered APIs first.
- [ ] Keep the credentials working until the assessment is fully closed; rotate
      them afterward.

---

## Notes that make next year cheap

CASA recertifies annually. Before you close this year out, write down:

- [ ] Which answers were "No" and what compensating controls you gave.
- [ ] Which commitments you made in writing (for example "planned remediation")
      so you can either deliver or restate them next time.
- [ ] Every fix you made and why, so a change that reintroduces a problem is
      recognizable.
- [ ] Where the evidence artifacts live.

The team that documents this turns the next assessment into a re-run. The team
that does not repeats the discovery from scratch.
