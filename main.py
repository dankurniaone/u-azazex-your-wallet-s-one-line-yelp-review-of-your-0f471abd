import os

LINE = (
    "★☆☆☆☆ Would not return: declined for $4.17 gum at 9:02, approved $89 "
    "for socks with his own face by lunch. I love him, but I was his alibi "
    "for both, and I am resigning."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
