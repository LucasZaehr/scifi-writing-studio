#!/usr/bin/env python3
"""Count writing patterns in a manuscript.

Usage:
    python count_patterns.py PATH [PATH ...] [--per-file] [--extra "word,phrase"] [--top 40]

PATH may be a text or Markdown file, or a folder of them.
Lines that are only a cue or note in square brackets, such as [FX: ...], are skipped.
Speaker labels at the start of a line (NAME: or **NAME:**) are not counted as text.

The script reports numbers only. What counts as too many is the author's decision.
"""
import argparse
import collections
import pathlib
import re
import sys

SENTENCE_START = r"(?:(?<=[.!?]\s)|(?<=[.!?][\"'\u201d\u2019]\s)|^)"

PATTERNS = [
    ("Sentence opens with And", SENTENCE_START + r"And\b"),
    ("Sentence opens with But", SENTENCE_START + r"But\b"),
    ("Sentence opens with Then", SENTENCE_START + r"Then\b"),
    ("Sentence opens with Not", SENTENCE_START + r"Not\b"),
    ("And then", r"\bAnd then\b"),
    ("One-word sentence", r"(?<=[.!?]\s)[A-Z][a-z]+\.(?=\s|$)"),
    ("nobody / no one", r"\b(nobody|no one)\b"),
    ("everyone / everybody", r"\bevery(one|body)\b"),
    ("for the first time", r"\bfor the first time\b"),
    ("for a (long) moment", r"\bfor a (long )?moment\b"),
    ("for a long time", r"\bfor a long time\b"),
    ("at that (very/same) moment", r"\bat (that|the) (very |same )*(moment|second)\b"),
    ("as if", r"\bas if\b"),
    ("like a / like an", r"\blike an? \b"),
    ("the way (comparison)", r"\bthe way (you|a|an|he|she|they|it|people|some)\b"),
    ("seemed / appeared to", r"\b(seem(s|ed)?|appear(s|ed)?) to\b"),
    ("couldn't help but", r"\bcould ?n[o']t help but\b"),
    ("something", r"\bsomething\b"),
    ("somehow / somewhere", r"\bsome(how|where)\b"),
    ("suddenly", r"\bsuddenly\b"),
    ("very", r"\bvery\b"),
    ("just", r"\bjust\b"),
    ("only", r"\bonly\b"),
    ("still", r"\bstill\b"),
    ("almost", r"\balmost\b"),
    ("little / small / tiny", r"\b(little|small|tiny)\b"),
    ("old", r"\bold\b"),
    ("soft / softly", r"\bsoft(ly)?\b"),
    ("quiet / quietly", r"\bquiet(ly)?\b"),
    ("slowly", r"\bslowly\b"),
    ("gentle / gently", r"\bgentl[ey]\b"),
    ("faint / faintly", r"\bfaint(ly)?\b"),
    ("hum / glow / flicker / shimmer", r"\b(hum|glow|flicker|shimmer)(s|med|ming|ed|ing)?\b"),
    ("smile / laugh / nod", r"\b(smil|laugh|nod)\w*\b"),
    ("tears / cry / sob", r"\b(tears?|cr(y|ies|ied|ying)|sobs?|sobbing)\b"),
    ("call(ed) it (term formula)", r"\b(call(s|ed)? (it|them|that|this)|they call(ed)?|people call)\b"),
    ("long dash", "[\u2014\u2013]"),
    ("ellipsis", r"\.\.\.|\u2026"),
    ("semicolon", ";"),
    ("curly apostrophe or quote", "[\u2018\u2019\u201c\u201d]"),
    ("straight apostrophe or quote", "['\"]"),
]

LABEL = re.compile(r"^\s*(\*\*)?[A-Z\u00c0-\u00de][A-Z0-9\u00c0-\u00de .'\-]{0,40}(\([^)]*\))?:(\*\*)?\s*")
CUE = re.compile(r"^\s*(\*\*)?\[[^\]]*\](\*\*)?\s*$")


def load(path: pathlib.Path) -> str:
    lines = []
    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        if CUE.match(line):
            continue
        line = LABEL.sub("", line, count=1)
        lines.append(line.replace("**", ""))
    return "\n".join(lines)


def collect(paths):
    files = []
    for p in paths:
        p = pathlib.Path(p)
        if p.is_dir():
            files += sorted(f for f in p.rglob("*") if f.suffix.lower() in (".md", ".txt"))
        elif p.exists():
            files.append(p)
        else:
            print(f"Not found: {p}", file=sys.stderr)
    return files


def count(text, patterns):
    out = collections.OrderedDict()
    for name, rx in patterns:
        out[name] = len(re.findall(rx, text, flags=re.IGNORECASE | re.MULTILINE)
                        if not rx.startswith(SENTENCE_START) and name != "One-word sentence"
                        else re.findall(rx, text, flags=re.MULTILINE))
    return out


def repeated_phrases(text, top):
    words = re.findall(r"[a-z\u00e0-\u00ff']+", text.lower())
    grams = collections.Counter()
    for n in (4, 5):
        for i in range(len(words) - n + 1):
            grams[" ".join(words[i:i + n])] += 1
    rows = [(g, c) for g, c in grams.most_common(600) if c >= 4]
    kept = []
    for g, c in rows:
        if any(g in k for k, _ in kept):
            continue
        kept.append((g, c))
        if len(kept) >= top:
            break
    return kept


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("paths", nargs="+")
    ap.add_argument("--per-file", action="store_true", help="also print counts for each file")
    ap.add_argument("--extra", default="", help="comma-separated extra words or phrases to count")
    ap.add_argument("--top", type=int, default=25, help="how many repeated phrases to list")
    args = ap.parse_args()

    patterns = list(PATTERNS)
    for item in [e.strip() for e in args.extra.split(",") if e.strip()]:
        patterns.append((f'"{item}"', r"\b" + re.escape(item) + r"\b"))

    files = collect(args.paths)
    if not files:
        sys.exit("No files to read.")

    texts = {f: load(f) for f in files}
    whole = "\n".join(texts.values())
    words = len(re.findall(r"\S+", whole))

    print(f"Files: {len(files)}   Words: {words}\n")
    print(f"{'Pattern':42s}{'Count':>7s}{'per 10,000 words':>20s}")
    for name, n in count(whole, patterns).items():
        print(f"{name:42s}{n:7d}{(n * 10000 / max(words, 1)):20.1f}")

    print(f"\nPhrases of four or five words used four times or more (top {args.top}):")
    for g, c in repeated_phrases(whole, args.top):
        print(f"{c:5d}  {g}")

    if args.per_file:
        for f, t in texts.items():
            w = len(re.findall(r"\S+", t))
            print(f"\n--- {f.name} ({w} words)")
            for name, n in count(t, patterns).items():
                if n:
                    print(f"{name:42s}{n:7d}")


if __name__ == "__main__":
    main()
