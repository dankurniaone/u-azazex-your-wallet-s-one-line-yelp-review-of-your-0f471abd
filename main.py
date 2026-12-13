import os

LINE = (
    "\u2605\u2605\u2606\u2606\u2606 Left alone with his impulses for one evening: "
    "by 9:40 he'd adopted a $74 houseplant named Gerald and a streaming "
    "service for documentaries about bridges. I need hazard pay."
)


def main():
    # Gate: UTF-8 text of 1 to 199 characters, not only white space.
    assert 1 <= len(LINE) <= 199 and LINE.strip()
    assert "\n" not in LINE and "  " not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
