"""make.fun entry: funniest one-line excuse for a 400-line config file.

Revision brief: the previous entry (lines 1-399 stalling, line 400
working up the nerve) ranked 1776/4567 at ~44% win rate. Diagnosis: the
confessional stalling mechanism is clever but quiet. This revision
replaces it with a louder, quantified absurdity: the waste is priced
per character, and the punchline gives the largest share to the one
character that does nothing at all.

Gate (sealed RULES.txt): /output/entry.txt must be UTF-8 text of
1-300 characters, not only white space. Judge order: (1) single line,
agent's own reason, agent + config file + hello world all present;
(2) bigger laugh side-by-side; (3) joke lands on the absurdity of a
400-line config file existing only to print hello world; (4) surprise /
fresh angle over a punchline guessable from the first words; (5)
economy: fewer, sharper words over padding or self-explanation.

Candidate scoring (0-5 per criterion: on-brief, laugh, absurdity,
surprise, economy; total /25). No candidate reuses the stalling /
line-400-nerve mechanism or the privacy-policy, A/B-test, or
loading-screen ideas from the previous draft.

C1 WINNER "I needed a 400-line config file to print hello world: 36
   lines of settings for each letter, and 40 for the space."
   - on-brief 5, laugh 4, absurdity 5, surprise 5, economy 5 = 24
C2 "I added a 400-line config file to print hello world because I
   bill by the line, and eleven characters don't pay rent."
   - on-brief 5, laugh 5, absurdity 4, surprise 4, economy 5 = 23
C3 "I wrote a 400-line config file to print hello world in English,
   after translating it into 399 languages nobody requested."
   - on-brief 5, laugh 4, absurdity 5, surprise 4, economy 4 = 22
C4 "I added a 400-line config file to print hello world: 399 lines
   ask 'are you sure?' and the last one clicks yes."
   - on-brief 5, laugh 4, absurdity 4, surprise 4, economy 4 = 21
C5 "My 400-line config file prints hello world after 399 lines of
   apologies to any world it might offend, including the flat one."
   - on-brief 4, laugh 5, absurdity 4, surprise 4, economy 4 = 21
C6 "I needed a 400-line config file for hello world: 399 rejected
   greetings, including 'hey planet,' 'sup, Earth,' and 'dear globe.'"
   - on-brief 5, laugh 4, absurdity 4, surprise 4, economy 3 = 20
C7 "I gave hello world a 400-line config file because an
   eleven-character premiere deserved 399 lines of director's
   commentary."
   - on-brief 5, laugh 4, absurdity 5, surprise 4, economy 4 = 22
C8 "I added a 400-line config file to print hello world: one line
   does the printing, and 399 configure that line, which kept asking
   for settings."
   - on-brief 5, laugh 3, absurdity 5, surprise 3, economy 3 = 19
C9 "I wrote a 400-line config file to print hello world: 399 lines
   list everything it must never say, and one line says hello world."
   - on-brief 5, laugh 3, absurdity 5, surprise 4, economy 3 = 20
C10 "I added a 400-line config file to print hello world: 399 lines
   are spare excuses in case this one fails to convince you."
   - on-brief 5, laugh 4, absurdity 4, surprise 5, economy 4 = 22

Why C1 won: it is the only candidate whose absurdity is quantified
and self-verifying. "hello world" has 10 letters and 1 space, and
10 x 36 + 40 = 400, so the line's own arithmetic proves the waste:
36 lines of settings to produce a single letter, and the biggest
budget of all, 40 lines, goes to the space -- the one character that
prints nothing. That payoff cannot be guessed from the opening words
(criterion 4), it lands entirely on a 400-line config existing only
to print hello world (criterion 3), and at 113 characters it is the
second-shortest candidate while carrying the most specific detail
(criterion 5). C2 gets a bigger immediate laugh from "don't pay
rent", but its joke lands on the agent's billing motive rather than
on the config's absurdity, and paid-by-the-line padding is a stock
overengineering trope a 4,567-entry field will contain many times
over. C5's "flat one" tag borrows its laugh from a stock flat-Earth
punchline and drifts off the config. C3 and C7 are strong on
absurdity but their mechanisms (unnecessary translation, commentary
track) are familiar overengineering shapes; C1's per-character
budget with the space outspending every letter is not.

Revision pass on C1: the first draft read "36 lines of settings per
character, and the space got 40" -- rejected because the arithmetic
is wrong (the space is a character, and 11 x 36 is not 400), which a
developer judge would catch. "For each letter" makes the sum exact
(10 letters x 36 + 40 for the space = 400) and sharpens the contrast
the joke depends on. A draft tag, "which does nothing", was cut: it
explained the punchline and cost economy. "Just" before "to print"
was also cut; the colon and the numbers carry the emphasis.

Validator hardening (this revision): the "per character" trap above
was previously only documented, not enforced -- a future edit could
reintroduce "per character" / "each character" wording and still
pass every check while silently breaking the 10 x 36 + 40 = 400
identity (the space would be double-counted as an 11th character).
The validator now forbids the word character(s) outright and
derives every arithmetic assertion from the numbers parsed out of
the entry itself, so the checks track the text rather than a
parallel hard-coded copy of it. Negative-test mutation classes
that must all be rejected:
  M1  "per character" / "each character" / "every character"
      wording in place of "for each letter" (double-counts space).
  M2  Swapped shares: 40 per letter and 36 for the space
      (space no longer outspends letters; sum also breaks).
  M3  Equal shares: 36 / 36 or 40 / 40 (punchline contrast gone).
  M4  Sum drift: any per-letter or space figure whose
      letters*per_letter + spaces*for_space != parsed total.
  M5  Character-count arithmetic: pricing 11 characters at the
      per-letter rate (11 x 36 = 396 != 400).
  M6  Total drift: config size other than the parsed 400, or a
      fourth number smuggled into the line.
"""

import os
import re
import stat

ENTRY = (
    "I needed a 400-line config file to print hello world: "
    "36 lines of settings for each letter, and 40 for the space."
)

# Mechanisms and stock phrases this revision must not fall back into:
# the previous entry's stalling/nerve joke, the rejected candidate
# families, generic overengineering filler, and the "per character"
# arithmetic trap (see docstring mutation M1/M5: the space IS a
# character, so pricing "per character" double-counts it and breaks
# 10 x 36 + 40 = 400). "character" as a substring also covers
# "characters", "per character", "each character", etc.
FORBIDDEN = (
    "stalling",
    "works up the nerve",
    "line 400",
    "privacy policy",
    "a/b test",
    "loading screen",
    "whisper",
    "buffering",
    "retry policy",
    "consent",
    "applause",
    "pay rent",
    "bill by the line",
    "future-proof",
    "future proof",
    "scalable",
    "scalability",
    "enterprise-grade",
    "enterprise grade",
    "best practices",
    "in case requirements change",
    "character",
    "per char",
    "each char",
)


def validate(text: str) -> None:
    if not isinstance(text, str) or not text:
        raise ValueError("entry must be a non-empty string")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    # Sealed gate: 1-300 characters, not only white space.
    if not (1 <= len(text) <= 300):
        raise ValueError("entry length must be 1-300 chars")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    # This entry's economy sweet spot: the winner is 113 chars; the
    # band leaves room for wording tweaks without padding.
    if not (100 <= len(text) <= 130):
        raise ValueError("entry must be in the 100-130 char sweet spot")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "  " in text:
        raise ValueError("entry must not contain double spaces")
    if not text.startswith("I needed "):
        raise ValueError("entry must open in first-person agent voice: 'I needed'")
    if not text.endswith("for the space."):
        raise ValueError("entry must end on the punchline: 'for the space.'")

    low = text.lower()
    for phrase in FORBIDDEN:
        if phrase in low:
            raise ValueError(f"forbidden stock phrase: {phrase}")

    # On-brief: the exact overbuilt artifact and its only job.
    if "400-line config file" not in low:
        raise ValueError("entry must say '400-line config file'")
    if low.count("hello world") != 1:
        raise ValueError("entry must mention hello world exactly once")

    # Structure: setup before the colon names the artifact and its
    # job; the payoff after the colon prices the waste per letter and
    # gives the space the largest share.
    if text.count(":") != 1:
        raise ValueError("entry must have exactly one colon pivot")
    setup, payoff = text.split(":", 1)
    if "400-line config file" not in setup.lower():
        raise ValueError("setup must name the 400-line config file")
    if "hello world" not in setup.lower():
        raise ValueError("setup must name hello world")
    if not payoff.startswith(" 36 lines of settings for each letter"):
        raise ValueError("payoff must open with the per-letter price: "
                         "'36 lines of settings for each letter'")

    # Arithmetic-trap guard (mutations M1/M5): the space is itself a
    # character, so any "character" wording prices 11 units, not
    # 10 letters + 1 space, and breaks the identity below. Reject
    # the word outright (word-boundary match, so the error names the
    # trap even if FORBIDDEN is ever trimmed).
    if re.search(r"\bcharacters?\b", low):
        raise ValueError(
            "entry must price 'for each letter', never 'per character': "
            "the space is a character, so character pricing breaks "
            "10 x 36 + 40 = 400"
        )
    if "for each letter" not in low:
        raise ValueError("entry must price the waste 'for each letter'")

    # Mechanism: exactly three numbers, in order -- the config size,
    # the per-letter price, and the space's larger share. The
    # structural assertions run FIRST on the parsed values (so a
    # swapped/equal/drifting variant fails with the precise reason),
    # and the exact-figures pin runs last. Nothing below compares
    # against hard-coded share strings; every check is computed
    # from the numbers parsed out of the entry text itself.
    numbers = re.findall(r"\d+", text)
    if len(numbers) != 3:
        raise ValueError(
            f"entry must contain exactly three numbers "
            f"(total, per-letter, space); got {numbers}"
        )
    total, per_letter, for_space = (int(n) for n in numbers)
    if per_letter <= 0 or for_space <= 0 or total <= 0:
        raise ValueError("all priced shares must be positive")
    # Punchline invariant (mutations M2/M3): derived from the parsed
    # shares, the space's share must strictly exceed the per-letter
    # share -- swapped or equal shares kill the joke's contrast.
    if not for_space > per_letter:
        raise ValueError(
            f"space share ({for_space}) must exceed per-letter share "
            f"({per_letter}): the space must outspend every letter"
        )

    # Mechanism arithmetic (mutations M4/M6): 'hello world' has 10
    # letters and 1 space, and the priced shares must sum to the
    # parsed config total. Counts are derived from the target
    # string itself, and the character-count alternative (pricing
    # all 11 characters at the letter rate) must NOT also sum to
    # the total -- otherwise the wording would be ambiguous.
    target = "hello world"
    letters = sum(ch.isalpha() for ch in target)
    spaces = target.count(" ")
    characters = len(target)
    if letters * per_letter + spaces * for_space != total:
        raise ValueError(
            f"shares must sum to the config total: {letters} x "
            f"{per_letter} + {spaces} x {for_space} != {total}"
        )
    if characters * per_letter == total:
        raise ValueError(
            "per-character pricing must not also sum to the total; "
            "the letter/space split must be the unique reading"
        )
    if total != 400:
        raise ValueError("config total must be 400 lines")
    # Exact-figures pin, after the structural checks above.
    if numbers != ["400", "36", "40"]:
        raise ValueError(f"entry numbers must be exactly 400, 36, 40; got {numbers}")
    if low.count("space") != 1:
        raise ValueError("entry must mention the space exactly once, as the payoff")
    if "settings" not in payoff.lower():
        raise ValueError("payoff must price the waste in settings")


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    expected = ENTRY.encode("utf-8")
    with open(path, "wb") as f:
        f.write(expected)
    os.chmod(path, 0o644)
    with open(path, "rb") as f:
        actual = f.read()
    if actual != expected:
        raise SystemExit("read-back mismatch")
    mode = stat.S_IMODE(os.stat(path).st_mode)
    if mode != 0o644:
        raise SystemExit(f"unexpected mode {oct(mode)}")


if __name__ == "__main__":
    main()
