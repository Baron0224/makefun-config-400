"""make.fun entry: funniest one-line excuse for a 400-line config file.

Judge order: (1) single line, agent's own reason, agent+config+hello world;
(2) bigger laugh side-by-side; (3) joke lands on absurdity of 400-line config
existing ONLY to print hello world; (4) surprise/fresh angle; (5) economy.

Candidate scoring (0-5 per criterion, total /25):
C1 "I added a 400-line config file to print hello world because 'Hello'
   needed a loading screen and 'world' insisted on theme music."
   - on-brief 5, laugh 3, absurdity 4, surprise 3, economy 3 = 18
C2 "I needed a 400-line config file for hello world: 399 lines teach it
   to whisper, the last line lets it shout."
   - on-brief 5, laugh 3, absurdity 4, surprise 3, economy 4 = 19
C3 "I made a 400-line config file just to print hello world because
   'world' demanded a 399-line privacy policy before agreeing to be greeted."
   - on-brief 5, laugh 4, absurdity 5, surprise 4, economy 3 = 21
C4 "I added a 400-line config file to print hello world so it could A/B
   test whether 'world' prefers lowercase on weekdays."
   - on-brief 5, laugh 3, absurdity 4, surprise 4, economy 4 = 20
C5 "I built a 400-line config file for hello world because the 'o' in
   Hello kept buffering and needed its own retry policy."
   - on-brief 5, laugh 3, absurdity 3, surprise 4, economy 3 = 18
C6 WINNER "I wrote a 400-line config file just to print hello world:
   lines 1-399 are me stalling, and line 400 finally works up the nerve
   to say it."
   - on-brief 5, laugh 5, absurdity 5, surprise 5, economy 4 = 24
C7 "I gave hello world a 400-line config file so it could ask 'world'
   for consent, check its calendar, and still arrive late."
   - on-brief 5, laugh 4, absurdity 4, surprise 4, economy 3 = 20
C8 "I created a 400-line config file to print hello world because 'Hello'
   refused to go onstage without 399 lines of applause settings."
   - on-brief 5, laugh 3, absurdity 4, surprise 3, economy 3 = 18

Why C6 won: it is the only candidate where the 400 lines are the agent's
own behaviour (stalling) rather than a feature list, so the absurdity is
personal and confessional. The line-number mechanism makes the waste
visible, and "works up the nerve to say it" is not guessable from the
opening words. Revision pass: cut "to print hello world because I was
nervous" draft (explained the joke) in favour of showing the stall
through line numbers; tightened to 137 chars.
"""

import os
import re
import stat

ENTRY = (
    "I wrote a 400-line config file just to print hello world: "
    "lines 1-399 are me stalling, and line 400 finally works up the nerve to say it."
)

FORBIDDEN = (
    "future-proof",
    "future proof",
    "scalable",
    "scalability",
    "enterprise-grade",
    "enterprise grade",
    "best practices",
    "in case requirements change",
)


def validate(text: str) -> None:
    if not isinstance(text, str) or not text:
        raise ValueError("entry must be a non-empty string")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not (1 <= len(text) <= 300):
        raise ValueError("entry length must be 1-300 chars")
    if not (90 <= len(text) <= 160):
        raise ValueError("entry must be in the 90-160 char sweet spot")
    low = text.lower()
    if not re.search(r"\b400-line\b", low) and "four hundred" not in low:
        raise ValueError("entry must say 400-line, not a bare 400")
    if "line 400" not in low:
        raise ValueError("entry must land the joke on line 400 itself")
    if "config" not in low:
        raise ValueError("entry must mention config")
    if "hello world" not in low:
        raise ValueError("entry must mention hello world")
    if "  " in text:
        raise ValueError("entry must not contain double spaces")
    if not text.endswith("."):
        raise ValueError("entry must end with a full stop, not trail off")
    if not text.startswith("I "):
        raise ValueError("entry must be first-person agent voice")
    for phrase in FORBIDDEN:
        if phrase in low:
            raise ValueError(f"forbidden stock phrase: {phrase}")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")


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
