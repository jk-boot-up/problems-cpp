# 1014. Best Sightseeing Pair — v2: Keep the best left spot

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** 1D DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/best-sightseeing-pair/)

## Problem

The score of `i < j` is `values[i] + values[j] + i - j`. Return the largest score.

**Example**
```
[8,1,5,2,6] → 11   (8 + 5 + 0 - 2)
[1,2]       → 2
```

**Constraints**
* `2 <= values.length <= 5 * 10^4`

## Approach: Keep the best left spot

> Split the score into a left part values[i] + i and a right part values[j] - j.

**One pass.** For every `j`, the best partner is the one with the largest `values[i] + i` before it. Keep this maximum while going through the array.

* Time: **O(n)** — one pass.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/best_sightseeing_pair.hpp` | Solution |
| `tests/best_sightseeing_pair_test.cpp` | Tests |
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

* [v1-score-all-pairs](../v1-score-all-pairs/README.md): Score all pairs (`O(n²)` time, `O(1)` space)
