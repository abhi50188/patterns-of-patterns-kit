"""vocab.py: the read level (the mini rules). Which words will the game accept?

Reads the gather file (.letterbox_words.json), writes .letterbox_accepted.json.
Rules: a real dictionary word (lowercase entry, so no names), common enough
(in the 80,000 most-used English words) unless --full, and not on the block
list (vocab_block.txt beside this script, one word per line, optional).
Words under 3 letters never reach here: the gather level drops them.

Run on its own:  python3 vocab.py [--full]
"""
import json, sys
from pathlib import Path
from wordfreq import top_n_list

HERE = Path(__file__).resolve().parent
WORDS, ACCEPTED, BLOCK = HERE / ".letterbox_words.json", HERE / ".letterbox_accepted.json", HERE / "vocab_block.txt"


def main(full=False):
    if not WORDS.exists():
        sys.exit("STOP: no word file. Run letterbox.py with the board first.")
    board = json.loads(WORDS.read_text())
    common = None if full else {w.upper() for w in top_n_list('en', 80000)}
    block = {l.strip().upper() for l in BLOCK.read_text().splitlines()} if BLOCK.exists() else set()
    keep = {w: v for w, v in board["words"].items()
            if (common is None or w in common) and w not in block}
    ACCEPTED.write_text(json.dumps({**board, "words": keep, "rules": "full" if full else "common"}))
    print(f"READ: {len(keep)} of {len(board['words'])} words accepted "
          f"({'full dictionary' if full else 'common words'}, {len(block)} blocked)")


if __name__ == "__main__":
    main("--full" in sys.argv)
