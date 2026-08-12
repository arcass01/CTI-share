# Answer-first page template

## The skeleton

```markdown
# {The literal question a customer types}

**Short answer:** {The complete answer in one to three sentences, inside the first 40
words. Bold it. It must stand alone with zero context from the rest of the page.}

{One paragraph of framing: why the answer is what it is, or what changed.}

---

## What is {term}?

**{Term} is {definition}.** {Two to four sentences of proof, contrast, or mechanism.}

## {Second question, phrased the way a human asks it}

**{Direct answer, bolded, first sentence.}** {Support.}

## {Third question}

...

---

## {The actionable core: numbered plays, steps, or options}

### 1. {Imperative headline: the action, not the concept}

{The mental model in one line. Why it works. Then:}

**Do this now:** {A single concrete action someone can finish this week.}

---

## {Comparison table where a distinction is being drawn}

| {Old / them} | {New / us} |
|---|---|
| ... | ... |

---

## How to start this week

1. ...
2. ...
3. ...

## Frequently asked questions

**{Adjacent question 1}**
{Two-to-four-sentence self-contained answer.}

**{Adjacent question 2}**
{...}
```

---

## Section-level rules

- **Self-containment:** every H2 section must make sense if it is the only thing quoted.
  Ban "as mentioned above", "as we saw", "building on the last section".
- **Answer, then proof.** Never proof, then answer.
- **Bold the liftable sentence** in each section. If you cannot identify one, the section
  is not answering anything.
- **First 40 words** carry the answer. Count them. Preamble, throat-clearing, and scene
  setting go after, or go away.
- **Tables and numbered lists** get lifted whole. Use them wherever a comparison or a
  sequence exists.
- **Named attribution** for third-party claims, in the sentence itself, not a footnote.
- **No em-dashes.** Colon, comma, period, or parentheses.

---

## Frontmatter

Adapt the field names to whatever CMS you run. The fields that matter for AEO are
`title`, `meta_description`, and `canonical`.

```yaml
---
title: "{Question-shaped title, under 60 chars if possible}"
slug: "{kebab-case-question}"
status: "draft"
meta_description: "{The short answer, compressed to ~155 chars. Not a teaser.}"
tags: ["...", "..."]
author: "{Brand or person}"
canonical: "https://{domain}/blog/{slug}"
image_prompt: "{Concrete visual metaphor for the shift the piece describes}"
---
```

Note the `meta_description` rule: it is the answer in miniature, not a curiosity hook.
Answer engines and SERP snippets both reward the answer.

---

## JSON-LD

### FAQPage (for the FAQ block)

```json
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "{Question exactly as it appears on the page}",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "{Answer text, matching the visible page copy}"
      }
    }
  ]
}
```

### Article (for the page itself)

```json
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "{H1}",
  "description": "{meta_description}",
  "datePublished": "{ISO date}",
  "dateModified": "{ISO date}",
  "author": { "@type": "Organization", "name": "{Brand}" },
  "publisher": {
    "@type": "Organization",
    "name": "{Brand}",
    "logo": { "@type": "ImageObject", "url": "https://{domain}/logo.png" }
  },
  "mainEntityOfPage": { "@type": "WebPage", "@id": "{canonical}" }
}
```

**Rules:** the schema text must match the visible copy. Never mark up an answer that is
not on the page. Every indexable page needs a self-referencing canonical.
