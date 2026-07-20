# Slop Detection Quick Reference Guide

## Quick Lookup Tables

### High-Confidence AI Markers (Flag on Sight)

| Term | AI Context (FLAG) | Valid Context (ALLOW) | Confidence |
|------|-------------------|----------------------|------------|
| delve (into) | "Let's delve into the world of..." | Archaeological digging, archival research | 95% |
| tapestry | "tapestry of innovation" | Bayeux Tapestry, textile art, Carole King album | 90% |
| landscape | "digital landscape" | Geography, photography, art | 85% |
| realm | "realm of AI" | Fantasy lit, monarchy, theology | 85% |
| unlock | "unlock your potential" | "unlock the door" (physical) | 80% |
| unleash | "unleash creativity" | "unleash the dogs" (literal) | 80% |
| elevate | "elevate your brand" | "elevate the platform" (physical) | 75% |
| foster | "foster innovation" | "foster care," "foster child" | 75% |
| empower | "empower users" | Legal "empowerment zone" | 75% |
| reimagine | "reimagine the future" | "reimagine a classic song" (creative) | 75% |
| embark | "embark on a journey" (metaphor) | "embark on a ship" (literal) | 80% |

### Marketing Slop Buzzwords (Immediate Flag)

| Buzzword | Typical Misuse | Confidence |
|----------|----------------|------------|
| game-changer | Minor product updates | 95% |
| paradigm shift | Slight procedural changes | 95% |
| synergy | Working together | 99% (classic BS) |
| disruptive | Generic descriptor without evidence | 90% |
| revolutionary | Incremental improvements | 90% |
| orchestrate | Scheduling tasks | 85% (unless music/K8s) |
| leverage | Using data/tools | 90% |
| harness | Using technology | 85% |
| supercharge | Minor speed improvement | 90% |
| democratize | Providing access | 85% |
| seamless integration | Anything requiring configuration | 80% |
| end-to-end solution | Vague completeness promise | 85% |
| mission-critical | Not actually critical | 80% |
| actionable insights | Charts/data you can use | 75% |

### Hedging Phrases (AI Risk Aversion)

| Phrase | Signal Strength |
|--------|----------------|
| "It is important to note..." | Very High |
| "It is worth considering..." | Very High |
| "One could argue..." | High |
| "While X is true, it is also important to acknowledge Y..." | Very High |
| "There is no one-size-fits-all answer..." | High |
| "However, it's crucial to remember..." | High |

**Detection Rule**: 3+ hedge phrases in single paragraph = High AI probability

### Syntactic Templates (AI Patterns)

| Template | Example | Detection |
|----------|---------|-----------|
| "Not only X, but also Y" | "Not only improves efficiency, but also enhances satisfaction" | High formal register in casual context |
| "X is a testament to Y" | "The success is a testament to hard work" | Biblical weight on mundane topics |
| "In the [adj] [noun] of..." | "In the rapidly evolving landscape of..." | Standard zero-shot opener |
| Sentence-initial conjunctive adverb | "Moreover, the cost is high. However, benefits are clear." | >15-20% of sentences = flag |

### Structural Patterns

| Pattern | Human Typical | AI Typical | Detection Method |
|---------|---------------|------------|------------------|
| Sentence length | High variance (SD > 8) | Low variance (SD < 5) | Calculate standard deviation |
| Em-dashes | <1 per 100 words | >3 per 100 words | Count frequency |
| Oxford comma | Variable usage | 100% consistent | Check consistency |
| Typos in informal text | Present | Absent | Look for perfect grammar + informal context |
| Bold formatting | Occasional emphasis | Every 3rd-4th word | Count bold instances |

### Colon-List Pattern (AI Signature)

**Pattern**: `**Header: Definition sentence.**`

**Example**:
```
**Efficiency:** The tool streamlines workflows to save time.
**Scalability:** The system grows with your business needs.
**Security:** Advanced encryption protects your data.
```

**Detection**: 3+ sequential instances = highly likely AI

### LinkedIn Broetry Format

**Characteristics**:
- >50% single-sentence paragraphs
- Emoji bullets (👇, 🚀, 🧵, ✅)
- Structure: Hook → Space → Story → Lesson → "Agree?"
- Flush left, no indentation (poem-like)

**Example**:
```
Marketing is dead. 🚀

Last week I lost my biggest client.

Here's what I learned:
• Authenticity beats tactics ✅
• Relationships matter 👇
• Trust takes time 🧵

Agree? 💭
```

### 2026-Era Patterns (Tier 8)

| Pattern | Example | Signal Strength |
|---------|---------|----------------|
| Contrast frame | "It's not just a tool — it's a mindset shift" | Very High (2+ instances) |
| Chatty residue | "Great question!", "I hope this helps" | Very High (any instance in published copy) |
| Rule-of-three overload | A triad in every paragraph ("build, launch, scale") | High |
| False range | "From startups to Fortune 500s..." | Moderate |
| "Boasts / underscores / testament to" | "boasts an intuitive interface" | High |
| Scene-setting adjectives | "In today's fast-paced digital world..." | High |

**Signal drift**: "delve" and em-dash overuse are weaker signals than in
2023-2024 (humans self-edit them out; newer models use them less). Weigh
cluster density across tiers over any single marker.

## Confidence Scoring Matrix

### Very High (90%+)
- 5+ Tier 1 AI markers
- + Structural uniformity
- + Multiple hedge phrases
- + Marketing buzzwords

### High (70-89%)
- 3-4 Tier 1 markers
- + Structural patterns
- OR heavy marketing slop alone

### Moderate (50-69%)
- 2-3 Tier 1 markers
- + Some structural elements
- Mixed human/AI signals

### Low (30-49%)
- 1-2 markers
- Ambiguous context
- Could be human style choice

### Minimal (<30%)
- Isolated markers
- Valid contextual use
- Strong human signals (variance, voice, typos)

## Common False Positives (Context Matters!)

### Academic Writing
- May legitimately use "landscape" in accepted metaphors
- "Delve" valid in archaeological/archival research contexts
- More formal tone doesn't equal AI

### Technical Documentation
- "Orchestration" is valid in DevOps/Kubernetes
- "Leverage" acceptable in specific technical contexts
- Structured formatting (lists, headers) is standard

### Pre-2023 Text
- Won't have AI markers (obviously)
- May have marketing slop if corporate

### Creative Writing
- "Realm" valid in fantasy literature
- "Embark on journey" acceptable in fiction
- Stylistic choices may mimic AI patterns

## Quick Decision Tree

```
1. Scan for "delve" (metaphorical)
   └─ Found → High probability, continue analysis
   └─ Not found → Continue to next check

2. Count Tier 1 markers (5+ terms)
   └─ 5+ → Very high probability
   └─ 3-4 → High probability
   └─ 1-2 → Continue to structural analysis

3. Check sentence variance
   └─ Low SD (<5) → AI likely
   └─ High SD (>8) → Human likely

4. Count hedge phrases per paragraph
   └─ 3+ → AI likely
   └─ 0-1 → Neutral

5. Check for marketing buzzwords
   └─ 5+ → Marketing slop
   └─ Mixed with AI markers → AI-generated marketing

6. Context disambiguation
   └─ Technical? → Check for valid technical terms
   └─ Academic? → Check for research context
   └─ Creative? → Check for genre conventions
   └─ Pre-2023? → No AI markers possible

7. Final verdict
   └─ Multiple positive signals → Flag as slop
   └─ Mixed signals → Note probability
   └─ Mostly false positives → Clear as human
```

## Cleanup Suggestions

### Instead of AI Slop → Use:

| AI Slop | Better Alternative |
|---------|-------------------|
| "Let's delve into..." | "Let's examine..." / "Let's look at..." |
| "rapidly evolving landscape" | "changing market" / "current field" |
| "rich tapestry of ideas" | "mix of ideas" / "combination of factors" |
| "unlock your potential" | "develop your skills" / "improve your abilities" |
| "embark on a journey" | "start" / "begin working on" |
| "It is important to note..." | Direct statement / Just say it |
| "foster innovation" | "encourage new ideas" / "support creativity" |
| "elevate the experience" | "improve" / "enhance" |
| "It's not just X — it's Y" | Make the claim about Y directly |
| "a testament to the team's dedication" | Say what the team actually did |
| "In today's fast-paced world..." | Delete; start with your point |

### Instead of Marketing Slop → Use:

| Marketing Slop | Better Alternative |
|----------------|-------------------|
| "game-changer" | "significant improvement" / "major advance" |
| "paradigm shift" | "major change" / "new approach" |
| "synergy" | "collaboration" / "combined effect" |
| "leverage insights" | "use data" / "apply findings" |
| "orchestrate workflow" | "organize tasks" / "coordinate work" |
| "seamless integration" | "works with" / "connects to" |
| "actionable insights" | "useful data" / "recommendations" |

## Pro Tips

1. **Single markers aren't enough**: Look for patterns and clusters
2. **Context is king**: Technical terms in technical contexts are valid
3. **Check the date**: Pre-2023 content can't have AI slop markers
4. **Human inconsistency**: Typos, varied sentence length = human signals
5. **Over-flagging is worse than under-flagging**: Be conservative with accusations
6. **Focus on substance**: The goal is better writing, not gotcha moments
