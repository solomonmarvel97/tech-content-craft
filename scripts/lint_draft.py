#!/usr/bin/env python3
"""Lint a content draft: AI tells, hook length, reading ease, structure checks.

Usage: python3 lint_draft.py draft.txt [--platform linkedin|x|instagram|hn]
Stdlib only. Prints findings; exit code 1 if any 'FIX' items.
"""
import re
import sys

TELLS = [
    "in today's fast-paced", "ever-evolving", "digital age", "game-changer", "game changer",
    "game-changing", "revolutionary", "groundbreaking", "cutting-edge", "next-level",
    "unlock", "unleash", "supercharge", "elevate", "empower", "harness", "leverage",
    "seamless", "delve", "tapestry", "realm", "here's the thing", "let's be honest",
    "let that sink in", "read that again", "in conclusion", "at the end of the day",
    "moving forward", "i'm excited to announce", "i'm thrilled", "humbled", "studies show",
    "it's not just", "this isn't", "thoughts?",
]
GREETINGS = ("hi ", "hey ", "hello", "welcome back", "good morning", "i've been thinking", "so, ")
LIMITS = {"x": 280, "linkedin": 3000, "instagram": 2200}  # character limits per post; re-check against platform docs

# Thresholds (heuristics from the writing guidance, tune to taste)
HOOK_WORDS_MAX = 20      # guidance is ~12 words; warn only past 20 so list-style hooks are not nagged
GRADE_MAX = 10           # above reading grade 10, posts get hard to skim on a phone
EM_DASH_MAX = 2          # many em dashes is a common sign of machine-written text
EXCLAIM_MAX = 2          # more than two reads as hype to technical readers
EMOJI_MAX = 1            # default style; the user's voice profile can override
RHYTHM_MIN_SENTENCES = 6 # need enough sentences before judging variety
RHYTHM_MIN_SPREAD = 6    # words between shortest and longest sentence; less is monotone
WALL_OF_TEXT_WORDS = 80  # a single block longer than this needs line breaks


def syllables(word):
    word = re.sub(r"[^a-z]", "", word.lower())
    if not word:
        return 0
    groups = re.findall(r"[aeiouy]+", word)
    n = len(groups)
    if word.endswith("e") and n > 1:
        n -= 1
    return max(1, n)


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(2)
    text = open(sys.argv[1], encoding="utf-8").read().strip()
    platform = None
    if "--platform" in sys.argv:
        platform = sys.argv[sys.argv.index("--platform") + 1].lower()

    fixes, warns = [], []
    low = text.lower()

    for t in TELLS:
        if t in low:
            fixes.append(f"AI tell: '{t}'")

    first_line = text.splitlines()[0].strip() if text else ""
    hook_words = len(first_line.split())
    if hook_words > HOOK_WORDS_MAX:
        warns.append(f"Hook is {hook_words} words; aim for about 12 or fewer")
    if first_line.lower().startswith(GREETINGS):
        fixes.append("Hook starts with a greeting or warm-up")

    em = text.count("—")
    if em > EM_DASH_MAX:
        warns.append(f"{em} em dashes; use at most one or two")
    ex = text.count("!")
    if ex > EXCLAIM_MAX:
        warns.append(f"{ex} exclamation marks")
    emoji = len(re.findall(r"[\U0001F300-\U0001FAFF☀-➿]", text))
    if emoji > EMOJI_MAX:
        warns.append(f"{emoji} emoji; check against the voice profile")

    words = re.findall(r"[A-Za-z']+", text)
    sents = [s for s in re.split(r"[.!?]+\s|\n", text) if s.strip()]
    if words and sents:
        wps = len(words) / len(sents)
        spw = sum(syllables(w) for w in words) / len(words)
        grade = 0.39 * wps + 11.8 * spw - 15.59
        print(f"Words: {len(words)}  Sentences: {len(sents)}  Avg sentence: {wps:.1f} words  Reading grade: {grade:.1f}")
        if grade > GRADE_MAX:
            warns.append("Reading grade above 10; use shorter sentences and plainer words")
        lens = [len(s.split()) for s in sents]
        if len(lens) >= RHYTHM_MIN_SENTENCES and max(lens) - min(lens) < RHYTHM_MIN_SPREAD:
            warns.append("Sentence lengths barely vary; mix short and longer sentences")

    if re.search(r"\b\d+(\.\d+)?\s?(%|percent\b|x\b)", low) and not re.search(r"\[(source|proof)", low):
        warns.append("Contains statistics; confirm each is yours or sourced")
    if "[needs proof" in low:
        fixes.append("Unresolved [NEEDS PROOF] marker")

    lim = LIMITS.get(platform or "")
    if lim and len(text) > lim:
        fixes.append(f"{len(text)} characters exceeds the {platform} limit of {lim}")

    if len(text.splitlines()) <= 1 and len(words) > WALL_OF_TEXT_WORDS:
        warns.append("Wall of text; add line breaks")

    for f in fixes:
        print("FIX  ", f)
    for w in warns:
        print("WARN ", w)
    if not fixes and not warns:
        print("No issues found")
    sys.exit(1 if fixes else 0)


if __name__ == "__main__":
    main()
