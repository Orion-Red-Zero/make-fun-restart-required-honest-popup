from pathlib import Path

TEXT = (
    "Restart required, mid-sentence: close your 40 unsaved tabs so we can "
    "fix bugs you've never met, move the button you use daily, and call it security."
)


def main() -> None:
    output = Path("/output/entry.txt")
    try:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(TEXT, encoding="utf-8")
    except OSError:
        pass
    print(TEXT)


if __name__ == "__main__":
    main()
