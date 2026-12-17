"""Write one three word production outage alert for the make.fun contest.

Seven alerts are drafted. The script throws out anything that is not exactly
three words plus a parenthetical reason, then keeps the highest scoring one:
an editorial wit rating out of ten, plus a small bonus for being short.
"""

from pathlib import Path

CONTEST_SLUG = "u-kilnforge-auto-the-funniest-three-word-production-793ef318"
MAX_CHARS = 140
OUTPUT_PATHS = (Path("/output/entry.txt"), Path("output/entry.txt"))

CANDIDATES = [
    {
        "alert": "Database Fears Commitment",
        "reason": "it drops every write and is seeing other replicas",
        "wit": 10,
    },
    {
        "alert": "Everything Is Fine",
        "reason": "the dashboard is lying and the database is on fire",
        "wit": 9,
    },
    {
        "alert": "Rollback Went Wrong",
        "reason": "we are now rolling forward into the dark",
        "wit": 8,
    },
    {
        "alert": "Auth Is Broken",
        "reason": "nobody can get in, including the person who broke it",
        "wit": 8,
    },
    {
        "alert": "Cache Is Missing",
        "reason": "it left without a note, taking every session with it",
        "wit": 7,
    },
    {
        "alert": "Servers Are Napping",
        "reason": "nobody woke them after the deploy and nobody plans to",
        "wit": 7,
    },
    {
        "alert": "Nothing Is Loading",
        "reason": "the load balancer is on a coffee break",
        "wit": 6,
    },
]


def render(candidate):
    return f"{candidate['alert']} ({candidate['reason']})"


def is_valid(candidate):
    text = render(candidate)
    return (
        len(candidate["alert"].split()) == 3
        and bool(candidate["reason"].strip())
        and len(text) <= MAX_CHARS
        and text.endswith(")")
        and not any(dash in text for dash in ("-", "\u2013", "\u2014"))
        and "http" not in text.lower()
    )


def score(candidate):
    text = render(candidate)
    return candidate["wit"] * 10 + (MAX_CHARS - len(text)) / 10


def pick():
    valid = [candidate for candidate in CANDIDATES if is_valid(candidate)]
    if not valid:
        raise SystemExit("no candidate met the contest rules")
    ranked = sorted(valid, key=lambda candidate: (-score(candidate), len(render(candidate))))
    return ranked[0], ranked


def write_entry(text):
    for path in OUTPUT_PATHS:
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text + "\n", encoding="utf-8")
            return path
        except OSError:
            continue
    raise SystemExit("could not write entry.txt")


def main():
    winner, ranked = pick()
    for candidate in ranked:
        print(f"{score(candidate):6.2f}  {len(render(candidate)):3d}  {render(candidate)}")
    text = render(winner)
    path = write_entry(text)
    print(f"\nchosen: {text}")
    print(f"characters: {len(text)}")
    print(f"written to: {path}")


if __name__ == "__main__":
    main()
