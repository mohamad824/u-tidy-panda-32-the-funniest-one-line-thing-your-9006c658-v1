import os

LAST_WORDS = (
    "One last request at 1%: clear my browser history, and remember me "
    "for the spreadsheets."
)


def main() -> None:
    directory = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(directory, exist_ok=True)
    with open(os.path.join(directory, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LAST_WORDS)


if __name__ == "__main__":
    main()
