"""Grandma's funniest one-liner, written to entry.txt."""
import os

LINE = "Call when you can, sweetie — no emergency, I just beat your grandfather at cards and need a witness."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
