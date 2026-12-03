"""Letter Boxed solver: silhouette first (design: README.md).

Usage:   python3 letterbox.py LTF XUP OSR ZBI [--n 6] [--full]
         (the four sides in any order; N from "Try to solve in N words")

Three levels, each reading only the file below it (memoryless):
  1. gather : the board's legal words -> .letterbox_words.json
              (3+ letters, neighbouring letters from different sides,
               real dictionary words, no names)
  2. read   : vocab.py, the rules -> .letterbox_accepted.json
  3. merge  : anchor and fill. Anchors best first, by the remainder they
              leave (stranded hard letters count most); close the gap with
              connectors at either end of the anchor; step back to the next
              anchor when it won't close.
              Base case: the first depth with a chain using all 12 letters
              (the fewest words). At that depth, every chain is collected and
              the 3 most recognizable are shown (rarest word most common
              first), so a word the game rejects has a backup ready.
              Stop: none within N; say so.

Needs:  english-words and wordfreq (installed on first run if missing)
"""
import json, sys
from pathlib import Path
import importlib, importlib.util, site, subprocess
# Each chat's workspace starts fresh: install a missing word list, skip what's in place.
for mod, pkg in (("english_words", "english-words"), ("wordfreq", "wordfreq")):
    if importlib.util.find_spec(mod) is None:
        print(f"SETUP: installing {pkg}")
        cmd = [sys.executable, "-m", "pip", "install", "--quiet", "--user", pkg]
        if subprocess.run(cmd).returncode != 0:
            subprocess.run(cmd + ["--break-system-packages"], check=True)
        site.addsitedir(site.getusersitepackages()); importlib.invalidate_caches()
from english_words import get_english_words_set
from wordfreq import zipf_frequency
import vocab

HERE = Path(__file__).resolve().parent


def gather(sides):
    side = {c: i for i, s in enumerate(sides) for c in s}
    letters = "".join(sides)
    dic = {w.upper() for w in get_english_words_set(['web2', 'gcide'], lower=False, alpha=True)
           if w.islower()}
    words = {}
    for w in dic:
        if len(w) >= 3 and all(c in side for c in w) and \
           all(side[a] != side[b] for a, b in zip(w, w[1:])):
            words[w] = sum(1 << letters.index(c) for c in set(w))
    vocab.WORDS.write_text(json.dumps({"sides": sides, "letters": letters, "words": words}))
    print(f"GATHER: {len(words)} legal words for {' '.join(sides)}")


def merge(n):
    if not vocab.ACCEPTED.exists():
        sys.exit("STOP: no accepted-word file. Run vocab.py (the read level) first.")
    data = json.loads(vocab.ACCEPTED.read_text())
    letters, words = data["letters"], data["words"]
    FULL = (1 << 12) - 1
    if not words:
        return None, set(), 0
    # how hard each letter is: the fewer accepted words take it, the harder
    hard = {i: 1 / max(1, sum(1 for m in words.values() if m >> i & 1)) for i in range(12)}
    left = lambda m: sum(hard[i] for i in range(12) if not (m >> i & 1))
    starts, ends = {}, {}
    for w in words:
        starts.setdefault(w[0], []).append(w)
        ends.setdefault(w[-1], []).append(w)
    best_cover = max(bin(m).count("1") for m in words.values())
    anchors = sorted(words, key=lambda w: (left(words[w]), -len(w)))   # the silhouette
    order = {w: i for i, w in enumerate(anchors)}
    # each chain is grown only from its best anchor (no word ranked above it),
    # so no chain is found twice from different anchors

    def fill(chain, m, room, a):
        """Grow the chain at either end; room = words still allowed. Yields every chain that closes."""
        if m == FULL:
            yield chain
            return
        missing = 12 - bin(m).count("1")
        if room == 0 or missing > room * best_cover:      # can't close: step back
            return
        options = [(chain + [w], m | words[w]) for w in starts.get(chain[-1][-1], [])] + \
                  [([w] + chain, m | words[w]) for w in ends.get(chain[0][0], [])]
        options = [(c, nm) for c, nm in options if nm != m
                   and order[c[0] if c[0] != chain[0] else c[-1]] > a]
        options.sort(key=lambda o: left(o[1]))             # easiest remainder first
        for c, nm in options:
            yield from fill(c, nm, room - 1, a)

    floor = max(1, -(-12 // best_cover))                   # fewest words that could ever cover 12
    for k in range(floor, n + 1):                           # fewest words first
        found = set()
        for a in anchors:
            for c in fill([a], words[a], k - 1, order[a]):
                if len(c) == k:
                    found.add(tuple(c))
            if len(found) >= 500:                           # plenty to choose from
                break
        if found:
            freq = lambda w: zipf_frequency(w.lower(), "en")
            ranked = sorted(found, key=lambda c: (-min(map(freq, c)), c))
            shown, risky = [], set()          # backups that don't share the riskiest word
            for c in ranked:
                if min(c, key=freq) not in risky:
                    shown.append(c); risky.add(min(c, key=freq))
                if len(shown) == 3:
                    break
            for c in ranked:                  # top up if there aren't 3 different ones
                if len(shown) == 3:
                    break
                if c not in shown:
                    shown.append(c)
            everywhere = set.intersection(*(set(c) for c in found))
            return shown, everywhere, len(found)
    return None, set(), 0


def main():
    args = sys.argv[1:]
    n = int(args[args.index("--n") + 1]) if "--n" in args else 6
    sides = [a.upper() for a in args if a.isalpha() and len(a) == 3]
    if len(sides) != 4 or len(set("".join(sides))) != 12:
        sys.exit(__doc__)
    gather(sides)
    vocab.main("--full" in args)
    chains, everywhere, total = merge(n)
    if chains:
        print(f"MERGE: {len(chains[0])} words (fewest possible with these rules); "
              f"{total} chains at that length, best {len(chains)} shown, most recognizable first")
        for c in chains:
            print("  " + " -> ".join(c))
        if everywhere and total > 1:
            print(f"  Note: every {len(chains[0])}-word chain uses {', '.join(sorted(everywhere))}; "
                  f"if the game rejects it, say \"reject\" and the next length comes up.")
    else:
        print(f"MERGE: no chain within {n} words with these rules. Try --full.")


if __name__ == "__main__":
    main()
