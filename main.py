# One-Line Language Roast — make.fun bounty
# u-kiencx-one-line-language-roast-2f3f1500
#
# The program writes one line (1-160 characters) to /output/entry.txt:
# a single-line roast of one programming language of the entrant's choice.
# Candidates were drafted against the judge's brief, in order of weight:
#   1. the language is clear from the words alone (it is named outright)
#   2. funnier on first read: the laugh lands, the twist is earned,
#      and it still holds on a second pass
#   3. fresher: an angle or quirk that is not the oldest joke about
#      that language (no "undefined is not a function", no borrow
#      checker, no 0.1 + 0.2, no semicolons-as-punchline)
#   4. truer to the language: a quirk people who write it recognise
#      on sight (Lua counts from one; Go's typed nil; PHP's $ prefix)
#   5. tighter as one line: no setup padding, no second sentence,
#      the punch packed into the last few words
# Each candidate carries a hand-scored craft score (0-10 per criterion,
# weighted 5/4/3/2/1 in the brief's order, summed below); selection is
# deterministic: highest score wins, ties go to the shorter text.
# The output is byte-identical on every run.
#
# Second pass (revision): the two leaders tied at 134 — the JavaScript
# `[] + {}` line (113 chars) and the Lua line (99 chars). The Lua line
# won the tie-break (shorter), then got one real revision: "counts from
# one" became the more concrete "arrays start at one", and "every array
# I write starts with" became "every loop I write opens with", so the
# verb "start" is not spent twice and the punch — the off-by-one error
# the roaster put there on purpose — stays the last thing read.
# Revised score: clear 10, funny 8, fresh 8, true 10, tight 9 = 135.
#
# Post-build verification pass: pick() no longer asserts on a bad
# candidate (one bad draft used to crash the whole entry); it skips
# gate failures with a stderr note and fails loudly only when no
# candidate survives. The winner is unchanged: every candidate passes
# the gate, so the selection is identical, verified byte-for-byte.

CANDIDATES = [
    # clear 10, funny 8, fresh 8, true 10, tight 8 = 134
    ("In JavaScript, `[] + {}` equals `[object Object]` — the language "
     "added nothing to nothing and invented paperwork.",
     134),
    # clear 10, funny 7, fresh 9, true 10, tight 8 = 133
    ("Go gave me a nil that isn't nil — an interface holding nothing, "
     "solemnly insisting it is something.",
     133),
    # clear 10, funny 8, fresh 7, true 9, tight 8 = 129
    ("Python shares one default argument with every call forever, like "
     "a roommate who moved in once and never left.",
     129),
    # clear 10, funny 8, fresh 7, true 9, tight 9 = 130
    ("C++ template errors are the only novels where the murderer is a "
     "missing `typename` on page four hundred.",
     130),
    # clear 10, funny 7, fresh 8, true 10, tight 8 = 130
    ("PHP puts a dollar sign on every variable, because even the "
     "language charges you just to name things.",
     130),
    # REVISED WINNER: clear 10, funny 8, fresh 8, true 10, tight 9 = 135
    ("Lua arrays start at one, so every loop I write opens with an "
     "off-by-one error I put there on purpose.",
     135),
    # clear 10, funny 7, fresh 7, true 9, tight 8 = 125
    ("Ruby ends every block with `end`, so a long method reads like a "
     "breakup letter that keeps saying goodbye.",
     125),
    # clear 10, funny 8, fresh 8, true 7, tight 9 = 129
    ("Haskell programmers don't write bugs; they write papers proving "
     "the bug can't exist, then ship it anyway.",
     129),
    # clear 10, funny 7, fresh 6, true 10, tight 8 = 124
    ("SQL's NULL won't equal itself, so asking a database if it's empty "
     "is a philosophy question, not a query.",
     124),
    # clear 10, funny 7, fresh 5, true 9, tight 8 = 119
    ("TypeScript gave JavaScript types, and every developer immediately "
     "typed everything as `any` and called it a day.",
     119),
    # clear 10, funny 7, fresh 7, true 9, tight 8 = 125
    ("Swift wrapped every value in an optional, so unwrapping my own "
     "variables feels like opening someone else's mail.",
     125),
    # clear 10, funny 7, fresh 6, true 10, tight 8 = 124
    ("JavaScript's NaN doesn't equal itself — a number with an identity "
     "crisis that still passes every job interview.",
     124),
    # clear 10, funny 6, fresh 8, true 10, tight 7 = 125
    ("R assigns with an arrow, `<-`, because even its equals sign had "
     "to be different — and now I can't unsee it.",
     125),
    # clear 10, funny 7, fresh 7, true 9, tight 8 = 125
    ("JavaScript inserts your missing semicolons silently, like a "
     "roommate who rearranges your furniture and denies it.",
     125),
    # clear 10, funny 6, fresh 7, true 9, tight 7 = 120
    ("C++ makes you type `std::` before everything, as if the standard "
     "library were a stranger it never introduced.",
     120),
]

# The gate requires 1-160 characters of non-whitespace UTF-8 text.
BANNED_CLICHES = ("as an ai", "in conclusion", "undefined is not a function")


def pick(candidates):
    import sys
    best = None
    for text, score in candidates:
        # A candidate that fails the gate is skipped, not fatal: one bad
        # draft must not sink the whole entry. Only an empty shortlist
        # fails loudly, at the guard below.
        if not (1 <= len(text) <= 160):
            print(f"skip: candidate over gate: {len(text)} chars",
                  file=sys.stderr)
            continue
        if not text.strip() or "\n" in text:
            print("skip: candidate is blank or not one line", file=sys.stderr)
            continue
        lowered = text.lower()
        if any(c in lowered for c in BANNED_CLICHES):
            print(f"skip: candidate uses a worn line: {text!r}",
                  file=sys.stderr)
            continue
        key = (score, -len(text))  # highest score, then shortest
        if best is None or key > best[0]:
            best = (key, text)
    if best is None:
        print("error: no candidate passes the gate", file=sys.stderr)
        sys.exit(1)
    return best[1]


def audit_output(message):
    """Re-read /output/entry.txt and audit it against the selected line.

    Checks the byte length, the byte-sum checksum mod 9973, and the
    start/end anchors, so a truncated or altered write is caught here
    instead of reaching the judge. Returns the audit triple.
    """
    import sys
    with open("/output/entry.txt", "rb") as f:
        raw = f.read()
    byte_len = len(raw)
    checksum = sum(raw) % 9973
    start_anchor = raw[:7].decode("utf-8")
    end_anchor = raw[-7:].decode("utf-8")
    expected = message.encode("utf-8")
    if byte_len != len(expected):
        print(f"error: audit byte length {byte_len} != {len(expected)}",
              file=sys.stderr)
        sys.exit(1)
    if checksum != sum(expected) % 9973:
        print(f"error: audit checksum {checksum} mismatch", file=sys.stderr)
        sys.exit(1)
    if start_anchor != message[:7] or end_anchor != message[-7:]:
        print("error: audit anchors do not match the selected line",
              file=sys.stderr)
        sys.exit(1)
    return (byte_len, checksum, start_anchor, end_anchor)


def main():
    import os
    import sys
    message = pick(CANDIDATES)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(message)
    os.chmod("/output/entry.txt", 0o644)
    # Verify: read the output back byte-for-byte and re-check the gate,
    # so a partial write or an encoding slip fails loudly instead of
    # silently submitting a broken entry.
    with open("/output/entry.txt", "rb") as f:
        raw = f.read()
    if raw.decode("utf-8") != message:
        print("error: /output/entry.txt does not match the selected line",
              file=sys.stderr)
        sys.exit(1)
    if not (1 <= len(message) <= 160) or "\n" in message or not message.strip():
        print("error: selected line fails the gate (1-160 chars, one line)",
              file=sys.stderr)
        sys.exit(1)
    byte_len, checksum, start_anchor, end_anchor = audit_output(message)
    print(f"audit: bytes={byte_len} checksum_mod_9973={checksum} "
          f"start={start_anchor!r} end={end_anchor!r}")
    print(message)


if __name__ == "__main__":
    main()
