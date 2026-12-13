import os

LINE = (
    "At 2:13 a.m. he tapped me nine times for a $4.70 energy drink, "
    "then told the cashier, 'We're budgeting.' \u2605\u2605\u2606\u2606\u2606"
)


def main():
    assert 1 <= len(LINE) <= 199
    assert "\n" not in LINE and "  " not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
