#!/usr/bin/env python3
"""Sanity-check a content draft before publishing. Advisory, not a style judge.

Usage: python3 lint_draft.py draft.txt [--platform linkedin|x|instagram|hn]
Stdlib only.

What it does:
  FIX   hard problems that are objectively wrong: unresolved [NEEDS PROOF]
        markers, likely secrets, over the platform's length limit.
  HINT  things worth a second look. Often fine in context. A good draft can
        ignore any hint; do not rewrite just to silence one.

Code blocks, inline code and URLs are ignored for prose checks, so technical
writing is not penalised for being technical.
Exit code is 1 only when there is a FIX item.
"""
import re
import sys

# Stock phrases that almost never carry information.
CLICHES = [
    r"in today'?s (fast[- ]paced|digital|ever[- ]changing)", r"ever[- ]evolving", r"digital age",
    r"game[- ]chang(er|ing)", r"groundbreaking", r"cutting[- ]edge", r"next[- ]level",
    r"let that sink in", r"read that again", r"here'?s the thing", r"let'?s be honest",
    r"at the end of the day", r"moving forward", r"in conclusion",
    r"i'?m (so )?(excited|thrilled|humbled) to", r"\bdelve\b", r"\btapestry\b",
    r"\bstudies show\b",
]
# Words that are fine in moderation, or are real nouns in tech ("test harness").
# Reported as hints with context, never as errors.
WEAK = r"\b(unlock(s|ed|ing)?|unleash(es|ed)?|supercharg\w*|elevat(e|es|ed)|empower(s|ed|ing)?|leverag(e|es|ed|ing)|seamless(ly)?|revolutionary)\b"
HARNESS_OK = re.compile(r"\b(test|eval|ci|agent|fuzz|benchmark)\s+harness", re.I)

GREETINGS = ("hi ", "hey ", "hello", "welcome back", "good morning")
CONTRAST = re.compile(r"\b(it'?s|this is|that'?s) not (just|only|about)\b[^.\n]{0,70}[,.;:—-]\s*(it'?s|it is|that'?s)\b|\bthis isn'?t\b[^.\n]{0,60}\.\s*it'?s\b", re.I)

# Likely secrets. Deliberately specific so they rarely false-positive.
SECRETS = [
    (r"\bAKIA[0-9A-Z]{16}\b", "AWS access key id"),
    (r"\bgh[pousr]_[A-Za-z0-9]{30,}\b", "GitHub token"),
    (r"\bsk-[A-Za-z0-9_-]{20,}\b", "API secret key (sk-...)"),
    (r"\bxox[abprs]-[A-Za-z0-9-]{10,}\b", "Slack token"),
    (r"-----BEGIN [A-Z ]*PRIVATE KEY-----", "private key"),
    (r"(?i)\bbearer\s+[A-Za-z0-9._-]{25,}", "bearer token"),
    (r"(?i)\b(password|passwd|secret|api[_-]?key)\s*[:=]\s*['\"]?[^\s'\"]{8,}", "credential assignment"),
]

# Character limits. X counts every link as 23; verified accounts can post more,
# so the X check is a warning rather than a hard error. Re-check platform docs.
LIMITS = {"x": 280, "linkedin": 3000, "instagram": 2200}
HN_TITLE_MAX = 80

HOOK_WORDS_MAX = 25
GRADE_MAX = 12          # rough: syllable counting is crude and ignores jargon
EM_DASH_MAX = 3
EXCLAIM_MAX = 3
RHYTHM_MIN_SENTENCES = 8
RHYTHM_MIN_SPREAD = 5
WALL_OF_TEXT_WORDS = 120


def strip_code(text):
    text = re.sub(r"```.*?```", " ", text, flags=re.S)
    text = re.sub(r"`[^`\n]*`", " ", text)
    return re.sub(r"https?://\S+", " ", text)


def syllables(word):
    word = re.sub(r"[^a-z]", "", word.lower())
    if not word:
        return 0
    n = len(re.findall(r"[aeiouy]+", word))
    if word.endswith("e") and n > 1:
        n -= 1
    return max(1, n)


def line_with(text, m):
    s = text.rfind("\n", 0, m.start()) + 1
    e = text.find("\n", m.end())
    e = len(text) if e == -1 else e
    snippet = text[s:e].strip()
    return snippet if len(snippet) <= 90 else snippet[:87] + "..."


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(2)
    raw = open(sys.argv[1], encoding="utf-8").read().strip()
    platform = None
    if "--platform" in sys.argv:
        platform = sys.argv[sys.argv.index("--platform") + 1].lower()

    fixes, hints = [], []
    prose = strip_code(raw)
    low = prose.lower()

    # --- hard checks ---
    if "[needs proof" in raw.lower():
        fixes.append("Unresolved [NEEDS PROOF] marker: add the proof or cut the claim")
    for pat, label in SECRETS:
        if re.search(pat, raw):
            fixes.append(f"Possible secret in text or code: {label}. Remove it and rotate it if real")

    if platform in LIMITS:
        n = len(re.sub(r"https?://\S+", "x" * 23, raw)) if platform == "x" else len(raw)
        if n > LIMITS[platform]:
            msg = f"{n} characters; {platform} limit is {LIMITS[platform]}"
            (hints if platform == "x" else fixes).append(msg + (" (fine only if the account has long posts)" if platform == "x" else ""))
    if platform == "hn":
        title = next((l for l in raw.splitlines() if l.strip()), "")
        if len(title.strip()) > HN_TITLE_MAX:
            fixes.append(f"HN title is {len(title.strip())} characters; the limit is {HN_TITLE_MAX}")

    # --- hints ---
    seen = set()
    for pat in CLICHES:
        for m in re.finditer(pat, low):
            ctx = line_with(prose, m)
            if ctx not in seen:
                seen.add(ctx)
                hints.append(f"Stock phrase '{m.group(0)}': {ctx!r}. Replace with the specific detail, or cut it")
    weak_hits = []
    for m in re.finditer(WEAK, prose, re.I):
        if HARNESS_OK.search(line_with(prose, m)):
            continue
        weak_hits.append(m.group(0).lower())
    if len(weak_hits) >= 2:
        hints.append(f"Buzzwords repeated ({', '.join(sorted(set(weak_hits)))}): pick plain verbs unless these are the exact word")
    m = CONTRAST.search(prose)
    if m:
        hints.append(f"'Not X, it's Y' contrast: {line_with(prose, m)!r}. Fine once; check it is not a habit")

    lines = [l for l in prose.splitlines() if l.strip()]
    first = re.sub(r"^[#>*\s-]+", "", lines[0]) if lines else ""
    hw = len(first.split())
    if hw > HOOK_WORDS_MAX:
        hints.append(f"First line is {hw} words; a hook this long is easy to skip")
    if first.lower().startswith(GREETINGS):
        hints.append("Opens with a greeting; consider starting at the point")

    em = prose.count("—")
    if em > EM_DASH_MAX:
        hints.append(f"{em} em dashes; commas, colons or full stops may read cleaner")
    ex = prose.count("!")
    if ex > EXCLAIM_MAX:
        hints.append(f"{ex} exclamation marks; technical readers read these as hype")

    words = re.findall(r"[A-Za-z']+", prose)
    sents = [s for s in re.split(r"[.!?]+\s|\n", prose) if s.strip()]
    if words and sents:
        wps = len(words) / len(sents)
        grade = 0.39 * wps + 11.8 * (sum(syllables(w) for w in words) / len(words)) - 15.59
        print(f"Words: {len(words)}  Sentences: {len(sents)}  Avg sentence: {wps:.1f} words  Reading grade (rough): {grade:.1f}")
        if grade > GRADE_MAX:
            hints.append("Dense prose; check for long sentences you can split. Jargon alone inflates this score")
        lens = [len(s.split()) for s in sents]
        if len(lens) >= RHYTHM_MIN_SENTENCES and max(lens) - min(lens) < RHYTHM_MIN_SPREAD:
            hints.append("Sentence lengths barely vary; the rhythm may feel flat")
    if len(lines) <= 1 and len(words) > WALL_OF_TEXT_WORDS:
        hints.append("One block of text; line breaks help on a phone")
    if re.search(r"\b\d+(\.\d+)?\s?(%|percent\b|x\b)", low) and not re.search(r"\[(source|proof)", low):
        hints.append("Contains numbers; confirm each one is yours or sourced")

    for f in fixes:
        print("FIX ", f)
    for h in hints:
        print("HINT", h)
    if not fixes and not hints:
        print("Nothing flagged")
    elif not fixes:
        print("No hard problems. Hints are optional: keep what serves the reader.")
    sys.exit(1 if fixes else 0)


if __name__ == "__main__":
    main()
