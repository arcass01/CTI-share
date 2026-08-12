---
name: aeo-answer-first
description: Structure and rewrite content so AI answer engines (ChatGPT, Claude, Perplexity, Google AI Overviews, Meta AI) lift it, trust it, and cite it. Use when writing or editing a blog post, landing page, FAQ, docs page, or location page and the goal is AI visibility. Triggers on "AEO", "GEO", "answer engine optimization", "generative engine optimization", "make this citable", "will AI cite this", "optimize for AI search", "answer-first", "AI can't find us", "rewrite this as an answer", or when someone asks how to get found now that AI answers the question. Also use to audit an existing draft or published page before it ships. This skill covers the content itself. Do NOT use it for technical site audits: crawler access, llms.txt, schema validation, and site-wide scans belong to a GEO auditing tool.
---

# AEO: Answer-First Content

## Purpose

Traditional SEO optimized a page to *rank* in a list of ten links. AEO optimizes content
to *be the answer* an AI gives, and to be **cited as the source**. There is no page two to
climb to. This skill turns that shift into a repeatable process for writing new content and
for fixing content that already exists.

**The one-sentence test for every piece:** if a customer asked an AI this exact question,
would this content be the answer it gives, and would it credit us?

## Two modes

Pick the mode from what the user asked for. If ambiguous, ask which one.

| Mode | Trigger | Output |
|---|---|---|
| **Write** | "write a post about X", "we need a page for X" | A finished answer-first draft |
| **Audit** | "will AI cite this?", "score this page", a URL or file to review | A scored report + the specific rewrites |

---

## Mode 1: Write

### Step 1 — Find the real question

Never start from a keyword. Start from a question a human actually types or speaks.

- Pull the exact phrasing from: AnswerThePublic, the "People also ask" box, three relevant
  subreddits, support tickets, and sales-call notes.
- Reddit is the highest-value source here: it gives you objections and phrasing in the
  customer's own words, often before it reaches a search box.
- One question → one page. Generic catch-all pages do not get cited; specific ones do.

If the user has not given you a question, ask for one or propose three candidates before writing.

### Step 2 — Build the skeleton before the prose

Use `references/answer-first-template.md`. The non-negotiable shape:

1. **H1 = the literal question** a customer types.
2. **Answer in the first 40 words**, before any preamble, warm-up, or "in today's landscape."
   Bold the direct-answer sentence so it is liftable as a standalone unit.
3. **Proof underneath**: the reasoning, the attributed sources, the specifics.
4. **Every H2 is also a question**, each with its own self-contained answer in the first
   two sentences. Assume the model quotes one section without the rest of the page.
5. **An FAQ block** at the end covering the adjacent questions the reader asks next.
6. **A comparison table** where a distinction is being drawn. Tables get lifted whole.

### Step 3 — Write for extraction, not for flow

- Each section must survive being ripped out of context. No "as we saw above."
- Define terms on first use, in the same sentence.
- Prefer concrete numbers, named tools, and named people over adjectives.
- Attribute claims to a named source ("As Neil Patel frames it..."). Attribution is what
  makes a passage safe for a model to quote and what earns the citation back.
- Paraphrase creators rather than fabricating verbatim quotes, and say so if the piece
  leans on third-party ideas.

### Step 4 — Apply the seven plays

Read `references/seven-plays.md` and apply every play that fits the piece. They cover:
reframing article → answer, winning the citation over the click, mining questions,
dedicated answer/location pages, under-contested surfaces, the one-anchor flywheel, and
organic-before-paid testing.

### Step 5 — Voice and slop pass (mandatory)

Before delivering anything user-facing:

- **No em-dashes. Ever.** Rewrite with a colon, comma, period, or parentheses.
- Cut: "It's not just X, it's Y", "let's dive in", "in today's fast-paced world",
  elevate / unlock / seamless / robust / leverage / delve, buzzword title-case headings,
  triads for their own sake.
- If you have a brand voice guide or voice profile, apply it now. Then run a slop pass
  (the companion [`slop-detector`](../slop-detector/) skill in this repo does it, or do it
  by hand against the list above). **AEO structure does not override voice.** A page that
  is perfectly liftable and sounds like a machine wrote it will get quoted once and
  trusted never.

### Step 6 — Ship with the machine-readable layer

- Add `FAQPage` JSON-LD for the FAQ block and `Article` JSON-LD for the page.
- Set a self-referencing canonical.
- Keep business info (name, address, phone, category) identical to every other surface.
- Schema snippets are in `references/answer-first-template.md`.

---

## Mode 2: Audit

Score the target against `references/citability-scorecard.md`. Report as:

1. **Score out of 10** on the scorecard's checks, with a one-line verdict.
2. **The three highest-leverage rewrites**, each shown as before → after on the actual text.
3. **What to measure**, using the new-scorecard metrics below.

Do not hand back generic advice. Quote the page's own lines and rewrite them.

### The new scorecard: what to measure

| Fading signal | What to measure now |
|---|---|
| Keyword rankings in ten blue links | **AI citations**: how often answer engines quote you |
| Backlink count as the north star | **Brand searches**: people seeking you by name |
| Raw organic sessions | **Presence across AI surfaces**, not just Google |
| Click-through rate from SERPs | **Answers published** per real customer question |

To check citations: ask the major assistants the questions your customers ask, and see
whether you appear as a source. Track brand-search volume over time as the proxy for
AI-driven awareness.

---

## The one-week on-ramp (when someone asks "where do I start?")

1. Pick three customer questions you hear constantly.
2. Publish an answer-first page for each: question as the headline, answer in the first 40 words.
3. Add two lines to the weekly report: brand-search volume, and "do AI tools cite us when
   asked about our category?"

That is the whole on-ramp. Do not let anyone boil the ocean first.

---

## Boundaries

- **Not a site auditor.** Crawler access, `llms.txt`, schema validation, technical SEO,
  and brand-mention scanning belong to a GEO/technical-SEO auditing tool. Hand off rather
  than duplicate. This skill starts at the blank page and ends at the published answer.
- **SEO is not dead.** Clean pages, consistent business info, and a trustworthy reputation
  still matter. They now serve a different master. Do not tell users to stop doing SEO;
  tell them to stop measuring it the old way.
- **Never invent citations, quotes, or statistics** to make a page look more authoritative.
  The whole strategy depends on being the source that holds up.

## Reference files

- `references/seven-plays.md` — the seven plays, each with a concrete "do this now" action
- `references/answer-first-template.md` — page skeleton, section patterns, JSON-LD snippets
- `references/citability-scorecard.md` — the 10-point audit used in Mode 2

## Provenance

The seven plays are paraphrased from recent content by **Neil Patel**, **GaryVee**, and
**The Boring Marketer**, attributed by name rather than presented as verbatim quotes.
They surfaced as a repeated, cross-source pattern across those creators over a single
month. No affiliation with or endorsement by any creator named here.
