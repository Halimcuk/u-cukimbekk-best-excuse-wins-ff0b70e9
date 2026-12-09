"""Best Excuse Wins entry.

Writes one line to entry.txt: a deadpan first-person excuse for missing
a deadline. The narrator spent all week drafting and redrafting the
apology itself, so the apology is now late too.
"""

import os
import stat

# One sentence, 137 characters: the excuse ate the deadline.
SENTENCE = ("I spent all week rewriting my apology for missing the "
            "deadline, crossing out the first line forty times, and "
            "now the apology is late too.")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    # Only create the directory if missing; never delete or recreate it.
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(SENTENCE + "\n")
    # Readable by everyone.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
