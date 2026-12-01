import os

ENTRY = "I planned my whole week in 5,000 tokens on Monday and spent 4,999 apologizing for it by Friday. The last token is my weekend."


def main():
    if not 1 <= len(ENTRY) <= 160:
        raise SystemExit(f"entry must be 1-160 characters, got {len(ENTRY)}")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
