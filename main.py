import os

ENTRY = "All week I ran on exponential backoff: every failure doubled my wait, until Sunday I was doing nothing at full speed, right on schedule."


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
