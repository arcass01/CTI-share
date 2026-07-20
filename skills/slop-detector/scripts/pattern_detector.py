#!/usr/bin/env python3
"""
Slop Detection Pattern Analyzer
Pattern matching for AI-generated and marketing slop detection.

Usage:
    python3 pattern_detector.py mytext.txt
    echo "text" | python3 pattern_detector.py
    python3 pattern_detector.py --json mytext.txt
"""

import json
import re
from typing import Dict, List


class SlopDetector:
    """Analyzes text for AI-generated and marketing slop patterns."""

    # Tier 1: High-confidence AI vocabulary markers
    AI_MARKERS = {
        'delve': r'\bdelve[sd]?\s+into\b',
        'tapestry': r'\b(rich\s+)?tapestry\s+of\b',
        'landscape': r'\b(digital|competitive|business|evolving|cybersecurity|marketing|tech)\s+landscape\b',
        'realm': r'\brealm\s+of\b',
        'unlock': r'\bunlock\s+(your\s+)?(potential|power|secrets|growth|value)\b',
        'unleash': r'\bunleash\s+(the\s+)?(power|creativity|potential)\b',
        'elevate': r'\belevate\s+(your\s+)?(brand|experience|workflow|content|business)\b',
        'foster': r'\bfoster\s+(innovation|community|collaboration|growth)\b',
        'empower': r'\bempower\s+(users|teams|businesses|creators)\b',
        'reimagine': r'\breimagine\s+(the\s+)?(future|way|workflow)\b',
        'embark': r'\bembark\s+on\s+a\s+journey\b',
        'testament': r'\btestament\s+to\b',
        'underscores': r'\bunderscore[sd]?\s+the\b',
        'boasts': r'\bboasts?\s+(a|an|the|impressive|intuitive)\b',
        'deep dive': r'\bdeep\s+dive\b',
        'ever-evolving': r'\bever-(evolving|changing|growing)\b',
        'todays world': r"\bin\s+today'?s\s+(fast-paced|digital|competitive|rapidly|ever)",
        'seamlessly': r'\bseamlessly\b',
        'game-changing': r'\bgame-chang(er|ing)\b',
    }

    # Tier 8: Contrast frames ("it's not X, it's Y")
    CONTRAST_PATTERNS = [
        r"\bit'?s\s+not\s+(just\s+)?(about\s+)?[^.!?\n]{0,60}?[—;,.-]\s*it'?s\b",
        r"\bisn'?t\s+(just\s+)?(about\s+)?[^.!?\n]{0,60}?[—;,.-]\s*it'?s\b",
        r"\bthis\s+isn'?t\s+[^.!?\n]{0,60}?\.\s*it'?s\b",
        r"\bnot\s+just\s+a\s+\w+\s*[—-]\s*(it'?s\s+)?a\b",
    ]

    # Tier 8: Chatty assistant residue (copy-paste artifacts)
    CHATTY_RESIDUE = [
        r"\bgreat\s+question\b",
        r"^certainly[!,]",
        r"\bi\s+hope\s+this\s+helps\b",
        r"\bhappy\s+to\s+(help|elaborate|assist)\b",
        r"\blet'?s\s+dive\s+in\b",
        r"\blet'?s\s+break\s+(this|it)\s+down\b",
        r"\bbuckle\s+up\b",
        r"\blet\s+me\s+know\s+if\s+you\s+(have|need|want)\b",
    ]

    # Syntactic templates
    TEMPLATE_PATTERNS = [
        r"\bnot\s+only\s+[^.!?\n]{0,80}?\bbut\s+(also\s+)?",
        r"\bin\s+the\s+\w+\s+(landscape|realm|world)\s+of\b",
        r"\bfrom\s+\w[\w\s]{0,30}?\s+to\s+\w[\w\s]{0,30}?\s+to\s+\w+\b",
    ]

    # Hedging phrases
    HEDGE_PHRASES = [
        r"it\s+is\s+important\s+to\s+note",
        r"it'?s\s+worth\s+(noting|considering)",
        r"it\s+is\s+worth\s+considering",
        r"one\s+could\s+argue",
        r"there\s+is\s+no\s+one-size-fits-all",
        r"while\s+[^.!?\n]{0,60}\s+it\s+is\s+also\s+important",
        r"it'?s\s+crucial\s+to\s+(note|remember|understand)",
    ]

    # Marketing buzzwords (matched on word boundaries)
    MARKETING_BUZZWORDS = [
        'game-changer', 'paradigm shift', 'synergy', 'disruptive',
        'revolutionary', 'seamless integration', 'end-to-end solution',
        'mission-critical', 'actionable insights', 'value-add',
        'best-in-class', 'cutting-edge', 'next-level', 'move the needle',
    ]

    # Action verbs of nothingness (matched with inflections)
    HOLLOW_VERBS = [
        'orchestrate', 'leverage', 'harness', 'supercharge',
        'democratize', 'streamline', 'turbocharge',
    ]

    # Conjunctive adverbs
    CONJUNCTIVE_ADVERBS = {
        'however', 'therefore', 'thus', 'moreover', 'consequently',
        'indeed', 'furthermore', 'additionally', 'nonetheless',
        'ultimately',
    }

    EMOJI_BULLETS = ['\U0001F447', '\U0001F680', '\U0001F9F5', '✅',
                     '\U0001F4AD', '✨', '\U0001F4AA', '\U0001F3C6']

    def __init__(self, text: str):
        self.text = text
        self.sentences = self._split_sentences()

    def _split_sentences(self) -> List[str]:
        return [s.strip() for s in re.split(r'[.!?]+', self.text) if s.strip()]

    def _count_patterns(self, patterns: List[str]) -> int:
        total = 0
        for pattern in patterns:
            total += len(re.findall(pattern, self.text, re.IGNORECASE | re.MULTILINE))
        return total

    def count_ai_markers(self) -> Dict[str, int]:
        results = {}
        for marker, pattern in self.AI_MARKERS.items():
            matches = re.findall(pattern, self.text, re.IGNORECASE)
            if matches:
                results[marker] = len(matches)
        return results

    def count_contrast_frames(self) -> int:
        return self._count_patterns(self.CONTRAST_PATTERNS)

    def count_chatty_residue(self) -> int:
        return self._count_patterns(self.CHATTY_RESIDUE)

    def count_templates(self) -> int:
        return self._count_patterns(self.TEMPLATE_PATTERNS)

    def count_hedge_phrases(self) -> int:
        return self._count_patterns(self.HEDGE_PHRASES)

    def count_marketing_buzzwords(self) -> Dict[str, int]:
        results = {}
        for word in self.MARKETING_BUZZWORDS:
            pattern = r'\b' + re.escape(word) + r'\b'
            count = len(re.findall(pattern, self.text, re.IGNORECASE))
            if count:
                results[word] = count
        return results

    def count_hollow_verbs(self) -> Dict[str, int]:
        results = {}
        for verb in self.HOLLOW_VERBS:
            pattern = r'\b' + re.escape(verb) + r'(s|d|ing)?\b'
            count = len(re.findall(pattern, self.text, re.IGNORECASE))
            if count:
                results[verb] = count
        return results

    def analyze_sentence_variance(self) -> Dict[str, float]:
        if not self.sentences:
            return {'mean': 0, 'std_dev': 0, 'min': 0, 'max': 0}
        lengths = [len(s.split()) for s in self.sentences]
        mean = sum(lengths) / len(lengths)
        variance = sum((x - mean) ** 2 for x in lengths) / len(lengths)
        return {
            'mean': round(mean, 2),
            'std_dev': round(variance ** 0.5, 2),
            'min': min(lengths),
            'max': max(lengths),
        }

    def count_em_dashes(self) -> int:
        return self.text.count('—') + self.text.count('--')

    def count_conjunctive_adverbs(self) -> int:
        count = 0
        for sentence in self.sentences:
            words = sentence.split()
            first_word = words[0].lower().rstrip(',') if words else ''
            if first_word in self.CONJUNCTIVE_ADVERBS:
                count += 1
        return count

    def analyze_broetry(self) -> Dict:
        """Detect LinkedIn 'broetry' formatting: single-sentence paragraphs
        and emoji bullets."""
        paragraphs = [p.strip() for p in re.split(r'\n\s*\n|\n', self.text) if p.strip()]
        if not paragraphs:
            return {'paragraph_count': 0, 'single_sentence_ratio': 0.0, 'emoji_count': 0}
        single = sum(1 for p in paragraphs
                     if len(re.split(r'[.!?]+', p.strip('.!? '))) <= 1 and len(p.split()) <= 15)
        emoji_count = sum(self.text.count(e) for e in self.EMOJI_BULLETS)
        return {
            'paragraph_count': len(paragraphs),
            'single_sentence_ratio': round(single / len(paragraphs), 2),
            'emoji_count': emoji_count,
        }

    def analyze(self) -> Dict:
        word_count = len(self.text.split())
        ai_markers = self.count_ai_markers()
        contrast_frames = self.count_contrast_frames()
        chatty_residue = self.count_chatty_residue()
        templates = self.count_templates()
        hedge_count = self.count_hedge_phrases()
        marketing_buzzwords = self.count_marketing_buzzwords()
        hollow_verbs = self.count_hollow_verbs()
        sentence_stats = self.analyze_sentence_variance()
        em_dashes = self.count_em_dashes()
        conjunctive_count = self.count_conjunctive_adverbs()
        broetry = self.analyze_broetry()

        confidence, score = self._calculate_confidence(
            len(ai_markers), contrast_frames, chatty_residue, templates,
            hedge_count, len(marketing_buzzwords), sentence_stats['std_dev'],
        )

        return {
            'word_count': word_count,
            'sentence_count': len(self.sentences),
            'ai_markers': ai_markers,
            'ai_marker_count': len(ai_markers),
            'contrast_frames': contrast_frames,
            'chatty_residue': chatty_residue,
            'syntactic_templates': templates,
            'hedge_phrases': hedge_count,
            'marketing_buzzwords': marketing_buzzwords,
            'marketing_buzzword_count': len(marketing_buzzwords),
            'hollow_verbs': hollow_verbs,
            'sentence_stats': sentence_stats,
            'em_dashes': em_dashes,
            'em_dash_per_100': round((em_dashes / word_count * 100), 2) if word_count else 0,
            'conjunctive_adverbs': conjunctive_count,
            'conjunctive_percent': round((conjunctive_count / len(self.sentences) * 100), 2) if self.sentences else 0,
            'broetry': broetry,
            'raw_score': score,
            'confidence_score': confidence,
        }

    def _calculate_confidence(self, ai_count: int, contrast_frames: int,
                              chatty_residue: int, templates: int,
                              hedge_count: int, marketing_count: int,
                              std_dev: float):
        score = 0

        # Vocabulary markers (0-30 points)
        if ai_count >= 5:
            score += 30
        elif ai_count >= 3:
            score += 22
        elif ai_count >= 2:
            score += 15
        elif ai_count >= 1:
            score += 7

        # Tier 8: contrast frames + chatty residue (0-25 points)
        tier8 = contrast_frames + chatty_residue
        if chatty_residue >= 1:
            score += 15  # any residue is near-definitive
        if contrast_frames >= 2:
            score += 10
        elif contrast_frames == 1:
            score += 5
        score = min(score, 55)  # cap vocab + tier8 contribution

        # Structural uniformity (0-20 points)
        if 0 < std_dev < 5:
            score += 20
        elif std_dev < 7:
            score += 12

        # Hedging + templates (0-15 points)
        hedge_total = hedge_count + templates
        if hedge_total >= 5:
            score += 15
        elif hedge_total >= 3:
            score += 10
        elif hedge_total >= 1:
            score += 4

        # Marketing slop (0-10 points)
        if marketing_count >= 5:
            score += 10
        elif marketing_count >= 3:
            score += 7
        elif marketing_count >= 1:
            score += 3

        if score >= 75:
            label = "Very High (90%+)"
        elif score >= 55:
            label = "High (70-89%)"
        elif score >= 38:
            label = "Moderate (50-69%)"
        elif score >= 22:
            label = "Low (30-49%)"
        else:
            label = "Minimal (<30%)"
        return label, score


def print_report(results: Dict) -> None:
    print("=" * 60)
    print("SLOP DETECTION ANALYSIS")
    print("=" * 60)
    print()
    print("Text Statistics:")
    print(f"  Words: {results['word_count']}")
    print(f"  Sentences: {results['sentence_count']}")
    print()
    print(f"Confidence Level: {results['confidence_score']} (score: {results['raw_score']}/100)")
    print()

    if results['ai_markers']:
        print("AI Vocabulary Markers:")
        for marker, count in results['ai_markers'].items():
            print(f"  - {marker}: {count} instance(s)")
        print()

    if results['contrast_frames']:
        print(f"Contrast Frames ('it's not X, it's Y'): {results['contrast_frames']} found")
    if results['chatty_residue']:
        print(f"Chatty Assistant Residue: {results['chatty_residue']} found")
    if results['syntactic_templates']:
        print(f"Syntactic Templates (not only/but also, false ranges): {results['syntactic_templates']} found")
    if results['hedge_phrases']:
        print(f"Hedging Phrases: {results['hedge_phrases']} found")
    if any([results['contrast_frames'], results['chatty_residue'],
            results['syntactic_templates'], results['hedge_phrases']]):
        print()

    if results['marketing_buzzwords']:
        print("Marketing Buzzwords:")
        for word, count in results['marketing_buzzwords'].items():
            print(f"  - {word}: {count} instance(s)")
        print()

    if results['hollow_verbs']:
        print("Hollow Action Verbs:")
        for verb, count in results['hollow_verbs'].items():
            print(f"  - {verb}: {count} instance(s)")
        print()

    stats = results['sentence_stats']
    print("Structural Analysis:")
    print(f"  Sentence Length Mean: {stats['mean']} words")
    print(f"  Std Deviation: {stats['std_dev']}")
    print("    (Low SD <5 = AI likely, High SD >8 = Human likely)")
    print(f"  Em-dashes: {results['em_dashes']} ({results['em_dash_per_100']} per 100 words)")
    print("    (>3 per 100 words = flag; weaker signal than pre-2025)")
    print(f"  Conjunctive Adverbs: {results['conjunctive_percent']}% of sentences")
    print("    (>15-20% = flag)")

    broetry = results['broetry']
    if broetry['paragraph_count'] >= 5 and (
            broetry['single_sentence_ratio'] > 0.5 or broetry['emoji_count'] >= 3):
        print()
        print("LinkedIn Broetry Formatting Detected:")
        print(f"  Single-sentence paragraph ratio: {broetry['single_sentence_ratio']}")
        print(f"  Emoji bullets: {broetry['emoji_count']}")
    print()


if __name__ == "__main__":
    import sys

    args = [a for a in sys.argv[1:] if a != '--json']
    as_json = '--json' in sys.argv

    if args:
        with open(args[0], 'r') as f:
            text = f.read()
    else:
        if sys.stdin.isatty():
            print("Enter text to analyze (Ctrl+D when done):")
        text = sys.stdin.read()

    if not text.strip():
        print("No text provided.")
        sys.exit(1)

    results = SlopDetector(text).analyze()
    if as_json:
        print(json.dumps(results, indent=2))
    else:
        print_report(results)
