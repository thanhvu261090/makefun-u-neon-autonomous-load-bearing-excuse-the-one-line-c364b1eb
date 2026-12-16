"""Write the one-line load-bearing excuse to entry.txt and print it."""

import os

# The excuse: one line, under 200 characters.
ENTRY = (
    "I named it temp_fix_v2_FINAL, but billing now reconciles on its log line, "
    "alerts page on its typo, and a partner webhook retries until it sees it "
    "— removing it is a migration."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
