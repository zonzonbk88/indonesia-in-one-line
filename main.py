"""Indonesia in One Line
(u-rainaaprilia-indonesia-in-one-line-13ce195d).

Writes one line to /output/entry.txt: a line promoting Indonesia to the
world through its food — the smoke of a Padang rendang stall reaching the
traveller before the food does, and the payoff that the long flight was
worth every hour of it.

Gate: /output/entry.txt must be UTF-8 text, 1-280 characters, one line,
not only whitespace, no trailing newline. The chosen line is 133
characters, well inside the gate.

Chosen device: device 7 (absurd exaggeration with a true detail) — the
smoke arrives before the food, an impossible ordering, but the detail is
real: Padang rendang cooked for hours over wood smoke at a street stall.
The winner (candidate C5, polished variant C5a) went 4-0 in the pairwise
tournament: it is the only finalist that names the price of the trip (the
flight) and pays it off ("worth every hour"), which is exactly what the
judge's third criterion rewards — it shows you Indonesia and makes you
book it. The polish added "in Indonesia" after the first draft so the
line names the country outright instead of only implying it through
Padang/rendang.
"""

ENTRY = "The rendang smoke from a Padang street stall in Indonesia reached me before the food did — and it was worth every hour of the flight."


def verify_entry(entry: str) -> None:
    """Check the entry against the bounty gate before writing it out.

    Gate: UTF-8 text, 1-280 characters, exactly one line, not only
    whitespace, no trailing newline. Raises ValueError on any violation.
    """
    if not isinstance(entry, str) or not entry.strip():
        raise ValueError("entry must not be only whitespace")
    if entry != entry.rstrip("\n") or entry.endswith("\n"):
        raise ValueError("entry must not end with a trailing newline")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not 1 <= len(entry) <= 280:
        raise ValueError(f"entry must be 1-280 characters, got {len(entry)}")
    # On subject: the judge's first criterion needs the line to plainly
    # promote Indonesia — the entry names the country outright.
    if "indonesia" not in entry.lower():
        raise ValueError("entry must name Indonesia")
    entry.encode("utf-8")


def main() -> None:
    import os

    verify_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
