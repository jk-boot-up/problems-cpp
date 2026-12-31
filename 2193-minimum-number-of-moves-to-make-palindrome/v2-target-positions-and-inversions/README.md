# 2193. Minimum Number of Moves to Make Palindrome — v2: Target positions and inversions

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Fenwick Tree &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-number-of-moves-to-make-palindrome/)

## Problem

In one move, two neighbouring characters are swapped. Return the fewest moves that turn `s` into a palindrome (always possible).

**Example**
```
"aabb"   → 2
"letelt" → 2
```

**Constraints**
* `1 <= s.length <= 2000`, lowercase letters

## Approach: Target positions and inversions

> Decide where each character has to go; the number of swaps is the number of inversions.

**Pairs from outside to inside.** The first character without a partner is matched with its last remaining copy; they get the next outer places on both sides. A character without a partner goes to the middle. This yields a target for each position. Sorting by neighbouring swaps takes as many swaps as there are pairs in the wrong order; a Fenwick tree counts them.

* Time: **O(n log n)** — one update and one query per character.
* Space: **O(n)** — targets, position lists and tree.

## Project layout

| Path | Contents |
|------|----------|
| `src/palindrome_moves.hpp` | Solution |
| `tests/palindrome_moves_test.cpp` | Tests |
| `tests/check.hpp` | Small test framework, no installation needed |
| `animation/index.html` | Animated walkthrough with spoken narration |
| `HOW_TO_RUN.md`, `.html`, `.pdf` | How to run this project, step by step |

## Build and test

Step-by-step guide: [Markdown](HOW_TO_RUN.md), [HTML](HOW_TO_RUN.html) or [PDF](HOW_TO_RUN.pdf).

This folder is a standalone project. It needs only a compiler with C++20 support (GCC 11, Clang 14 or newer).

```bash
make            # builds and runs the tests
make sanitize   # the same with the address and undefined behaviour sanitizers
```

Or with CMake:

```bash
cmake -B build && cmake --build build && ctest --test-dir build --output-on-failure
```

## Animation

Open [`animation/index.html`](animation/index.html) in a browser. It has three tabs:

* **Problem:** the statement and the key idea.
* **Walkthrough:** pick a scenario and press **Play**. Each step is animated and read aloud by your browser's speech
  engine (use the 🔊 *Narration* button to turn the voice on or off; Amy reads unless you choose another voice from the list). Keys: space = play/pause, ← / → = step, 1–9 = scenario.
* **Complexity:** time and space cost, plotted against the common growth curves, and compared with the other approaches.

Switch between Light, Medium and Dark themes in the header.

## Other approaches

* [v1-really-swap](../v1-really-swap/README.md): Really swap (`O(n²)` time, `O(n)` space)
