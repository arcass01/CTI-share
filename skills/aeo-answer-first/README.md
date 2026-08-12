# AEO: Answer-First Content

A Claude skill that structures your content so AI answer engines lift it, trust it,
and **cite you as the source**.

Traditional SEO optimized a page to *rank* in a list of ten links. When an assistant
returns one synthesized answer instead, the job changes: be the source inside that
answer. There is no page two to climb to.

SEO is not dead. But if you are still reporting only on rankings and raw sessions, you
are measuring a game that is ending.

## What it does

**Write mode** takes you from a real customer question to a published answer-first page:

1. Find the actual question people ask, in their words (Reddit and AnswerThePublic, not
   a keyword tool).
2. Build the skeleton before the prose: question as the H1, complete answer in the first
   40 words, proof underneath.
3. Write for extraction, so every section survives being quoted alone.
4. Apply the seven plays.
5. Voice and slop pass, because a liftable page that sounds like a robot gets quoted once.
6. Ship the machine-readable layer: FAQPage + Article JSON-LD, canonical, consistent
   business info.

**Audit mode** scores an existing draft or published page out of 10 on citability and
hands back the three highest-leverage rewrites, quoted against your own text.

## The seven plays

1. **Reframe every piece as an answer, not an article.** An article is something you
   write. An answer is something a machine can lift and attribute.
2. **Win the citation, not the click.** The click may never come. Reputation consistency
   across the web is what decides who gets quoted.
3. **Mine the questions people will ask next.** You cannot be the answer if you do not
   know the question.
4. **Build dedicated answer and location pages.** One question, one page, one
   unambiguous answer. Catch-all pages do not get cited.
5. **Optimize for the surfaces nobody else is.** Everyone is fighting over Google. Meta
   AI is roughly a billion users and almost nobody is optimizing for it.
6. **Run the one-anchor content flywheel.** One anchor asset, many derivatives. Creating
   from scratch every time is what kills the program in month three.
7. **Test organically before you pay a cent.** Interest media shows content by interest,
   not follower count, so the organic feed is a free test harness.

Full detail, with a concrete "do this now" action for each, is in
[`references/seven-plays.md`](references/seven-plays.md).

## The new scorecard

| Fading signal | What to measure now |
|---|---|
| Keyword rankings in ten blue links | **AI citations**: how often answer engines quote you |
| Backlink count as the north star | **Brand searches**: people seeking you by name |
| Raw organic sessions | **Presence across AI surfaces**, not just Google |
| Click-through rate from SERPs | **Answers published** per real customer question |

## Quick start

```bash
# install for one project
mkdir -p .claude/skills
cp -r skills/aeo-answer-first .claude/skills/

# or for all your projects
cp -r skills/aeo-answer-first ~/.claude/skills/
```

Then ask naturally:

- "Write an answer-first page on how long implementation takes."
- "Will AI cite this?" (paste a draft or a URL)
- "Score this page for citability."

**Not using Claude Code?** `SKILL.md` is plain markdown. Paste it into any capable AI
chat, then paste your draft after it.

## The one-week on-ramp

If you do nothing else:

1. Pick three customer questions you hear constantly.
2. Publish an answer-first page for each: question as the headline, answer in the first
   40 words.
3. Add two lines to your weekly report: brand-search volume, and "do AI tools cite us
   when asked about our category?"

The teams that win AEO did not boil the ocean. They started answering, measured
citations, and compounded from there.

## What's in the folder

| File | What it is |
|---|---|
| `SKILL.md` | The skill itself: both modes, the process, the boundaries |
| `references/seven-plays.md` | Each play as model → why it works → do this now |
| `references/answer-first-template.md` | Page skeleton, section rules, frontmatter, JSON-LD |
| `references/citability-scorecard.md` | The 10-point audit, scoring bands, anti-patterns |

## What it deliberately does not do

- **Technical site audits.** Crawler access, `llms.txt`, schema validation, and
  site-wide scans need a different tool. This one starts at the blank page.
- **Invent authority.** It will not fabricate quotes, statistics, or citations. The
  entire strategy depends on being a source that holds up.

## Attribution

The seven plays are paraphrased from recent content by Neil Patel, GaryVee, and The
Boring Marketer, attributed by name rather than quoted verbatim. They surfaced as a
repeated, cross-source pattern across those creators over a single month. No affiliation
with or endorsement by any creator named here.

MIT licensed. Use it, adapt it, ship it.
