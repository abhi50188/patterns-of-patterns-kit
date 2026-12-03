# Patterns of Patterns Kit

Grow a proven workflow without letting it rot: start each new piece from the closest proven one, then check that the borrowing stayed honest.

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24764946.svg)](https://doi.org/10.5281/zenodo.24764946)

This kit accompanies the white paper *Patterns of Patterns: Extending Memoryless Recursions to Search Problems* (Sharma, 2026). It follows the [Memoryless Recursion Kit](https://github.com/abhi50188/memoryless-recursion-kit), which builds and proves workflows, and the [TJ++ Logic Engine](https://github.com/abhi50188/tj-plus-plus-logic-engine), which checks the structure of a text.

---

## The idea in three lines

1. **Start from what's proven.** A new piece borrows the closest proven recursion's shape and parts, and writes only the difference.
2. **Match the silhouette first.** Compare shapes blindfolded (what it repeats over, a judgment, the stop, who gets the result, depth) before reading the details.
3. **Clean the borrowing.** Look-alike lanes share their parts, a borrowed step says what's missing when starved, and the code's dependencies run one way.

---

## Quick start

```
git clone https://github.com/abhi50188/patterns-of-patterns-kit
cd patterns-of-patterns-kit
python3 clean.py                                  # every clean check on the two sample lanes
python3 clean.py --example broken/starved_merge   # merge without its named stop → Starve flags
python3 clean.py --example broken/rebuilt_lane    # a lane that rebuilt its read level → Parts flags
python3 clean.py --example broken/loop            # two scripts that depend on each other → Structure flags
```

Each broken copy changes one thing and trips one check.

The solver is the paper's worked example of a borrow: a search built on the same shape as the summary lane (data in, read, combine, result out), then cleaned and proven.

```
cd letterbox
python3 letterbox.py LTF XUP OSR ZBI --n 6    # BOZO → OUTSTRIP → PITIFUL → LOX: all twelve letters in four words
python3 letterbox.py COH IMU PEL ADT --n 4    # PIECEMEAL → LOUDMOUTH and POETICAL → LOUDMOUTH: two answers, two words each
```

A board has no single answer: any chain that uses all twelve letters within the target counts, and the solver shows the best few at the fewest words.

---

## What's in here

| Path | What it is |
|---|---|
| `letterbox/` | The Letter Boxed solver: gather legal words → read the game's rules → merge into the fewest-word chain |
| `summary/` | A small lane with a report's shape (bring → read → combine → send) on made-up numbers |
| `*/shape.txt` | Each lane's shape, one line per level, outermost first |
| `checks/parts.py` | Look-alike lanes have the same parts: a read level, named stops, a named base case |
| `checks/starve.py` | Each step, with one input taken away, stops and names it; with everything there, it proceeds |
| `checks/structure.py` | Dependencies run one way (triangular, every eigenvalue zero) and each lane is one piece |
| `clean.py` | Runs all three and prints the scorecard |
| `broken/` | Three broken copies, each changing one thing, each with a note saying what breaks |

---

## What clean proves, and what it doesn't

Clean checks that a system is still built the same way, which is what makes it safe to borrow from. It doesn't replace the prover (ends, cancel, sync, rewind, take-away, pairs); use the Memoryless Recursion Kit for those. Like the prover, it checks structure, not content.

Python 3.9 or later. The solver also uses two free word lists (`english-words`, `wordfreq`), which it installs on first run. MIT license for the code; the paper is CC BY 4.0.
