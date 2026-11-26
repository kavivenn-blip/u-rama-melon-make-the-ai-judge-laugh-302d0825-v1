"""Write the selected one-line office joke to the grader's output file.

The joke is a fixed string chosen during the build: a single line about
office life, under 200 code points. The program takes no input, makes no
network calls, and always writes the same bytes, so two runs are identical.
"""

import os

JOKE = (
    "My calendar blocked 'focus time'; my manager booked over it with a "
    "meeting titled 'quick sync about focus time', which I attended from "
    "the parking lot."
)


MAX_LENGTH = 200


def main() -> None:
    if len(JOKE) > MAX_LENGTH:
        raise ValueError(f"joke is {len(JOKE)} code points, over the {MAX_LENGTH} limit")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(JOKE)
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, path)


if __name__ == "__main__":
    main()
