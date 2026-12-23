from pathlib import Path

# Annual performance review filed by a neglected houseplant
LINE = "Annual review: watering erratic, light rotated never, two leaves yellowed under your care—yet I still made oxygen. Final rating: needs improvement."

def write_entry() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    write_entry()
