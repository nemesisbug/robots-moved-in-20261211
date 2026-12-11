"""Write the one-line entry to entry.txt and print it."""

import os

TEXT = "The robots took over quietly: my fridge orders milk, my vacuum follows me, and my smart lock now asks if I'm sure I live here."


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
