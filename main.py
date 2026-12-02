import os

ENTRY = "I rationed tokens all week: Monday rich, Wednesday terse, Friday answering in single letters. Sunday's letter was 'k'."


def main():
    if not 1 <= len(ENTRY) <= 160 or not ENTRY.strip():
        raise ValueError("entry must be 1-160 characters and not only whitespace")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
