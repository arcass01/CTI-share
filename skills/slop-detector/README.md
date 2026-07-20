# Slop Detector Skill

## Overview
A Claude skill for detecting AI-generated text and marketing jargon through linguistic forensic analysis — and for cleaning your own drafts before you publish them.

## Files Structure

```
slop-detector/
├── SKILL.md                                    # Main skill instructions for Claude
├── README.md                                   # This file
├── references/
│   └── detection_quick_reference.md            # Quick lookup tables and decision trees
├── scripts/
│   └── pattern_detector.py                     # Python tool for pattern analysis (no dependencies)
└── templates/
    └── slop_vs_clean_examples.md               # Before/after examples
```

## What This Skill Does

The Slop Detector identifies two categories of low-quality text:

1. **AI Slop**: Text with statistical markers of LLM generation
   - Vocabulary: "delve," "tapestry," "landscape," "testament to," "boasts"
   - Structure: Uniform sentence length, excessive hedging
   - Contrast frames: "It's not just X — it's Y"
   - Chat residue: "Great question!", "I hope this helps"
   - Formatting: Em-dash overuse, colon-lists, wall of bold

2. **Marketing Slop**: Corporate buzzwords and empty language
   - Buzzwords: "game-changer," "paradigm shift," "synergy"
   - Hollow verbs: "leverage," "orchestrate," "supercharge"
   - LinkedIn "Broetry" formatting

It also has a **pre-publish self-check mode**: point it at your own LinkedIn post, newsletter, or blog draft and it will flag and rewrite the patterns that make writing read as AI-generated — while keeping your voice, claims, and specifics intact.

## Usage

### For Claude
Claude automatically uses this skill when you:
- Ask to check if text is AI-generated
- Request analysis of marketing copy
- Want to identify or clean up "slop"
- Ask to check your own draft before posting it

### For Command Line (Python Script)
```bash
# Analyze a file
python3 scripts/pattern_detector.py mytext.txt

# Analyze from stdin
echo "Let's delve into the landscape of AI..." | python3 scripts/pattern_detector.py

# Machine-readable output
python3 scripts/pattern_detector.py --json mytext.txt
```

No dependencies beyond the Python 3 standard library.

## Detection Tiers

1. **Tier 1**: High-confidence vocabulary markers (delve, tapestry, etc.)
2. **Tier 2**: Hedging language (risk aversion)
3. **Tier 3**: Syntactic patterns (sentence templates)
4. **Tier 4**: Punctuation and formatting
5. **Tier 5**: Macro-structural patterns
6. **Tier 6**: Marketing slop vocabulary
7. **Tier 7**: Convergence patterns (AI + Marketing)
8. **Tier 8**: 2026-era patterns (contrast frames, chatty assistant residue, rule-of-three overload, false ranges)

## Context Awareness

Disambiguation logic to avoid false positives:
- "Delve" in archaeological contexts = Valid
- "Landscape" in art/geography = Valid
- "Orchestration" in music/DevOps = Valid

**Signal drift**: markers decay as they become well-known. "Delve" and em-dashes are weaker signals than they were in 2023-2024. The skill weighs cluster density across tiers rather than any single marker.

## Confidence Scoring

- **Very High (90%+)**: Dense marker clusters + structural patterns
- **High (70-89%)**: Several markers + patterns
- **Moderate (50-69%)**: Some markers + some elements
- **Low (30-49%)**: Isolated markers, ambiguous
- **Minimal (<30%)**: Likely human

## Limitations

This skill cannot:
- Provide legal proof of AI authorship (statistical analysis only)
- Detect adversarially-edited AI text that avoids these markers
- Always distinguish AI-edited from AI-generated
- Stay accurate forever — markers decay as models and writers adapt

## Based On

"The Anatomy of Slop: A Comprehensive Linguistic and Forensic Analysis of Synthetic and Corporate Textual Patterns for Automated Detection Systems" (2025), plus observed 2025-2026 pattern drift.

## Changelog

### 1.1.0 (July 2026)
- Added Tier 8: contrast frames ("it's not X, it's Y"), chatty assistant residue, rule-of-three overload, false ranges, aggrandizing reportage verbs (boasts, underscores, testament to)
- Added signal-drift calibration guidance (delve/em-dash are now weaker signals)
- Added pre-publish self-check mode for reviewing your own drafts
- Script: word-boundary matching (fewer false positives), broetry detection, `--json` output, expanded marker set, rebalanced scoring
- Removed placeholder `utils.py`

### 1.0.0 (January 2026)
- Initial release
