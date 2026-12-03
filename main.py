"""Write a specific test line to entry.txt in the configured output directory."""

import os

LINE = "My therapist suggested writing angry letters and then burning them, which creates a wonderful atmosphere for the neighborhood fire department."


def main():
    content = LINE + "\n"
    if not (1 <= len(content) <= 200 and content.strip()):
        raise ValueError("Invalid content constraints")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")

    with open(out_path, "w", encoding="utf-8") as f:
        f.write(content)

    if out_dir != "/output":
        try:
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(content)
        except Exception:
            pass

    print(out_path)
    print(len(content))


if __name__ == "__main__":
    main()
# Entry validated: output is 1-200 chars, one line, deterministic.
