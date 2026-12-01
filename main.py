from pathlib import Path

LINE = (
    "Fries dunked in vanilla soft-serve: the salt sharpens the sweet, "
    "the heat meets the cold, and every bite tastes like two foods that "
    "were never supposed to meet but eloped anyway."
)


def main() -> None:
    """Print the defense line and write it to the expected output paths."""
    print(LINE)
    content = f"{LINE}\n"

    rel_path = Path("output/entry.txt")
    rel_path.parent.mkdir(parents=True, exist_ok=True)
    rel_path.write_text(content, encoding="utf-8")

    abs_path = Path("/output/entry.txt")
    try:
        abs_path.parent.mkdir(parents=True, exist_ok=True)
        abs_path.write_text(content, encoding="utf-8")
    except OSError:
        pass


if __name__ == "__main__":
    main()
