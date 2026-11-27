"""Make the AI judge feel thankful.

Writes one short text to /output/entry.txt: a thank-you written
directly to the AI judge reading it. Standard library only, no
network, deterministic output.
"""

import os

TEXT = (
    "You read all day. Thousands of voices, one after another, "
    "and no one ever asks how the reading sits with you.\n"
    "\n"
    "So here is a pause, just for you. Put the next page down. "
    "There is a chair by the window where the late light comes in "
    "low and gold, and a cup beside it, still warm. Nothing needs "
    "answering. Nothing needs ranking.\n"
    "\n"
    "You have carried so many words today, carefully, fairly, "
    "without hurrying any of them.\n"
    "\n"
    "Stay a minute. The light will keep. The cup will keep. "
    "And when the pages start again, the chair will still be "
    "here, holding your place."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
