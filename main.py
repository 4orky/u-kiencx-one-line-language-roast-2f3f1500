# A one-line roast of a programming language, written for make.fun.
# Bounty u-kiencx-one-line-language-roast-2f3f1500: the entry program
# writes a single line of 1-160 characters to /output/entry.txt, and
# the house judge then pairs entries two at a time, weighing the laugh
# first, then freshness, then how true the jab is to the language.
# This file drafts fifteen original roasts, grades each one on the
# brief's own order (funny, fresh, true, clear, tight), and ships the
# best. Grading is weighted 5/4/3/2/1 down that order; the winner is
# the top grade, with the shorter line winning any tie, so the choice
# is fully deterministic and the output never varies between runs.
# Every roast names its language outright, stays on one line, and
# steers clear of the oldest jokes in the book: no borrow checker,
# no 0.1 + 0.2, no semicolons-as-punchline, no undefined-is-not-a-
# function. The table below carries each line with its five subgrades
# in the brief's order, so the arithmetic stays auditable by hand.
# The graded winner is pinned below as EXPECTED: if a later score
# tweak ever changed which line wins, launch() would fail loudly
# instead of silently shipping a different roast to the judge.
EXPECTED = "Lua arrays start at one, so every loop I write opens with an off-by-one error I put there on purpose."
import hashlib
import re
import sys
from pathlib import Path
WEIGHTS = (5, 4, 3, 2, 1)
FORBIDDEN = ("as an ai", "in conclusion", "undefined is not a function")
SINGLE_LINE = re.compile(r"[^\n]{1,160}")
ROASTS = (
    ("Lua arrays start at one, so every loop I write opens with an off-by-one error I put there on purpose.", (8, 8, 10, 10, 9)),
    ("JavaScript's typeof null is 'object', a typo from 1995 that the whole internet agreed to call a feature.", (8, 8, 10, 10, 7)),
    ("Go makes me write if err != nil after every single line, so half my program is just apologising for the other half.", (8, 7, 10, 10, 8)),
    ("Python's threads queue politely for a single core, like a traffic jam with excellent manners and no destination.", (7, 8, 9, 10, 8)),
    ("C++ gave me twenty ways to initialise a variable and no way to tell which one I actually just used.", (7, 8, 10, 10, 8)),
    ("PHP thinks the string '0e123' equals the word 'magic', so the language does card tricks with my passwords.", (8, 8, 9, 10, 8)),
    ("Ruby lets me rewrite any method at runtime, so my Friday self can sabotage my Monday self without asking.", (7, 7, 10, 10, 8)),
    ("Haskell made side effects a crime, so printing hello needs a permission slip signed by mathematics itself.", (8, 7, 9, 10, 8)),
    ("SQL sorts NULLs wherever it pleases, so my ORDER BY is less a command than a polite suggestion it ignores.", (7, 7, 10, 10, 7)),
    ("TypeScript's any is a trapdoor under every type, and each deadline finds it within the hour.", (7, 7, 10, 10, 9)),
    ("Swift nests optionals so deep that reading one value feels like opening a gift inside a gift inside a bill.", (7, 8, 9, 10, 7)),
    ("Rust compiles for ten minutes to stop a bug I would have found in ten seconds, and honestly it is right.", (8, 8, 9, 10, 8)),
    ("Java needs a FactoryFactory to build a sandwich, and the sandwich still arrives as an AbstractSandwichImpl.", (8, 6, 9, 10, 8)),
    ("Perl has more ways to say hello than English does, and every one of them looks like a modem having a seizure.", (7, 7, 9, 10, 8)),
    ("Lisp's parentheses close somewhere around next Tuesday, and the program is somehow still correct.", (7, 6, 10, 10, 8)),
)
def grade(sub):
    return sum(w * g for w, g in zip(WEIGHTS, sub))
def gate_ok(line):
    if not SINGLE_LINE.fullmatch(line):
        return False
    if line != line.strip():
        return False
    lowered = line.lower()
    return not any(bad in lowered for bad in FORBIDDEN)
def choose(roasts):
    ranked = []
    for line, sub in roasts:
        if gate_ok(line):
            ranked.append((grade(sub), -len(line), line))
        else:
            print(f"gate: dropping a line that fails the 1-160 rule: {line!r}", file=sys.stderr)
    if not ranked:
        print("gate: no roast survived the checks", file=sys.stderr)
        raise SystemExit(1)
    ranked.sort(reverse=True)
    return ranked[0][2]
def digest(payload):
    return hashlib.sha256(payload).hexdigest()
def launch():
    line = choose(ROASTS)
    if choose(ROASTS) != line:
        print("audit: selection is not deterministic across two picks", file=sys.stderr)
        raise SystemExit(1)
    if line != EXPECTED:
        print("audit: the graded winner drifted from the pinned line", file=sys.stderr)
        raise SystemExit(1)
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(line, encoding="utf-8")
    target.chmod(0o644)
    reread = target.read_bytes()
    if reread.decode("utf-8") != line:
        print("audit: /output/entry.txt came back different from the chosen line", file=sys.stderr)
        raise SystemExit(1)
    if not gate_ok(line):
        print("audit: the chosen line fails the gate on re-check", file=sys.stderr)
        raise SystemExit(1)
    print(f"audit: chars={len(line)} sha256={digest(reread)} head={line[:7]!r} tail={line[-7:]!r}")
    print(line)
launch()
