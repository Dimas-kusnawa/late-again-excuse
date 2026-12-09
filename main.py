"""Late Again: The One-Line Excuse-Off.

Writes a single excuse for arriving late (one sentence, under 140
characters) to /output/entry.txt, or to $MAKEFUN_OUTPUT_DIR/entry.txt
when that variable is set.
"""

LINE = "Sorry I'm late \u2014 my phone died at 3%, so I navigated here using vibes and one very confident stranger."

# Deterministic by design: one fixed line, no randomness, no time,
# no network, Python standard library only.


def main():
    import os

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
