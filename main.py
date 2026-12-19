"""Write the one-line excuse for being late to work."""

import os

ENTRY = "Sorry — my satnav rerouted me through a farmers' market, behind a tractor carrying 200 pumpkins, and straight into a school photo where I'm now in row three."


def main():
    os.makedirs("/output", exist_ok=True)
    tmp_path = "/output/entry.txt.tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    os.replace(tmp_path, "/output/entry.txt")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
