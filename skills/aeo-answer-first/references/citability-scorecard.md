# Citability scorecard

Ten binary checks. Score each 1 or 0, report the total, then fix the failures in order of
the leverage column. Do not report a score without quoting the page's own text.

| # | Check | Passes when | Leverage |
|---|---|---|---|
| 1 | **Question headline** | The H1 is the literal question a customer types, not a topic or a brand phrase | High |
| 2 | **40-word answer** | A complete, self-contained answer appears in the first 40 words, before any framing | High |
| 3 | **Liftable sentence** | Each H2 section has one bolded sentence that stands alone as an answer | High |
| 4 | **Self-contained sections** | No section depends on "as above", "as we saw", or prior context | High |
| 5 | **Question-shaped H2s** | Subheads are questions or imperatives, not nouns ("Our Approach", "Overview") | Medium |
| 6 | **Named attribution** | Third-party claims name the source in the sentence itself | Medium |
| 7 | **Structured blocks** | At least one table or numbered list where a comparison or sequence exists | Medium |
| 8 | **FAQ block** | Adjacent follow-up questions are answered on-page, each self-contained | Medium |
| 9 | **Machine layer** | FAQPage + Article JSON-LD present, matching visible copy, self-referencing canonical | Medium |
| 10 | **Consistency** | Business name, category, and contact details match every other surface (site, GBP, reviews, social) | High |

## Scoring

- **9-10** — Citable. Ship it, then measure citations.
- **6-8** — Fixable in one pass. Name the specific rewrites.
- **3-5** — Structural rewrite. The page is an article; it needs to become an answer.
- **0-2** — Start from the template, not from this draft.

## Reporting format

```
Score: 6/10

Verdict: {One line. What the page is doing instead of answering.}

Fix 1 ({check #}, high leverage)
Before: "{quoted line from the page}"
After:  "{the rewrite}"

Fix 2 ...
Fix 3 ...

Then measure: {which of the four new-scorecard metrics applies here}
```

## Anti-patterns that fail this scorecard

- **The warm-up paragraph.** "In an era where AI is reshaping search..." Delete it. The
  answer moves up.
- **The mega-guide.** One page trying to answer nine questions answers none of them
  liftably. Split it.
- **The unattributed claim.** "Studies show 73% of buyers..." with no named source. A
  model will not risk quoting it, and if it does, you get no credit.
- **The teaser meta description.** "Curious how AEO works? Read on." Replace with the
  answer, compressed.
- **Schema that outruns the page.** FAQ markup for questions that are not visibly
  answered. This is a manual-action risk, not a clever trick.
- **Voice sacrificed to structure.** Answer-first does not mean robotic. The piece still
  has to sound like a person. Run the voice pass after the structure pass, never instead
  of it.
