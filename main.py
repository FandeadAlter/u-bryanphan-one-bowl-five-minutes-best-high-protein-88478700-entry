import os
import re
import sys
import unicodedata

ENTRY = (
    "Toss 1 cup shredded leftover chicken + cool cucumber in satay sauce—"
    "2 tbsp peanut butter, soy, lime, honey, sriracha—"
    "crushed peanuts atop: sweet-spicy crunch, ~42g protein, 4 min."
)

MAX_CHARS = 180
PROTEIN_RE = re.compile(r"~?\d+(?:\.\d+)?\s*g\s+protein\b", re.IGNORECASE)
TIME_RE = re.compile(r"\b\d+(?:\.\d+)?\s*(?:min|mins|minute|minutes)\b", re.IGNORECASE)


def validate(entry):
    """Return a list of (check_name, passed, detail) for the entry line."""
    checks = []

    one_line = bool(entry) and "\n" not in entry and "\r" not in entry
    checks.append(("one line", one_line, f"{entry.count(chr(10)) + 1} line(s)"))

    within_limit = len(entry) <= MAX_CHARS
    checks.append(
        ("at most 180 chars", within_limit, f"{len(entry)}/{MAX_CHARS} chars")
    )

    protein = PROTEIN_RE.search(entry)
    checks.append(
        (
            "quantified protein figure",
            protein is not None,
            protein.group(0) if protein else "none found",
        )
    )

    time_claim = TIME_RE.search(entry)
    checks.append(
        (
            "time claim",
            time_claim is not None,
            time_claim.group(0) if time_claim else "none found",
        )
    )

    control = [c for c in entry if unicodedata.category(c) == "Cc"]
    checks.append(
        ("no control chars", not control, f"{len(control)} control char(s)")
    )

    return checks


def check():
    checks = validate(ENTRY)
    for name, passed, detail in checks:
        print(f"{'PASS' if passed else 'FAIL'}: {name} ({detail})")
    print(ENTRY)
    print(len(ENTRY))
    if not all(passed for _, passed, _ in checks):
        raise SystemExit(1)
    print("OK: entry satisfies all checks")


def main():
    if "--check" in sys.argv[1:]:
        check()
        return
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
