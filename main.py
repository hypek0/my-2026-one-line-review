"""Write a short year-in-review entry to /output/entry.txt."""
from pathlib import Path


def main():
    fragments = [
        "Two stars: 2026 opened strong, ",
        "then 214 plot twists, no editor, ",
        "and the lead kept renewing himself ",
        "for another season nobody asked for.",
    ]
    text = "".join(fragments)
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    assert 1 <= len(text) <= 200, len(text)
    output_path = output_dir / "entry.txt"
    output_path.write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
