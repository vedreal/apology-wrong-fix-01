"""Apology After the Wrong Fix: write the chosen one-line apology to
/output/entry.txt. Deterministic: no input, no randomness, no network,
no wall-clock use. The line is a fixed constant, so every run writes
the exact same bytes."""

LINE = (
    "Sorry. I fixed the wrong bug so confidently that I deleted "
    "the old code first. The old code was the only thing holding "
    "it together."
)


def main():
    import os

    # The gate requires 1 to 200 characters of UTF-8 text, not only
    # whitespace. Fail loudly instead of submitting an invalid entry.
    if not 1 <= len(LINE) <= 200 or not LINE.strip():
        raise ValueError("apology line fails the 1-200 character gate")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Re-read what we wrote: the graded bytes must be exactly the line.
    with open(path, "r", encoding="utf-8", newline="") as f:
        if f.read() != LINE:
            raise ValueError("written entry does not match the line")


if __name__ == "__main__":
    main()
