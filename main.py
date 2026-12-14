from pathlib import Path

TEXT = "I asked my AI assistant to remind me to be spontaneous, and it scheduled it for Thursday at 4:15 with a calendar invite."


def main() -> None:
    assert "\n" not in TEXT
    assert 0 < len(TEXT) <= 140, len(TEXT)
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT, encoding="utf-8")
    print(TEXT)


if __name__ == "__main__":
    main()
