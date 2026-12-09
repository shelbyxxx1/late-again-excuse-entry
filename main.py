"""Write a deterministic, one-line excuse to the configured output directory."""

import os


EXCUSE = (
    "Sorry I'm late, my barber needed his laptop fixed "
    "and I still needed the other half of my haircut."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as output_file:
        output_file.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
