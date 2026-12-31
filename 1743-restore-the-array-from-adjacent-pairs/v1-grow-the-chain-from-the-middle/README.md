# 1743. Restore the Array From Adjacent Pairs — v1: Grow the chain from the middle

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Hashmap &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/restore-the-array-from-adjacent-pairs/)

## Problem

Every pair of neighbours of a forgotten array of `n` unique numbers is given in `adjacentPairs`, in any order and direction. Return the array (either direction is accepted).

**Example**
```
[[2,1],[3,4],[3,2]]     → [1,2,3,4]
[[4,-2],[1,4],[-3,1]]   → [-2,4,1,-3]
```

**Constraints**
* `2 <= n <= 10^5`

## Approach: Grow the chain from the middle

> Start with any pair and keep searching for a pair that continues one of the two ends.

**Join pairs.** Put the first pair in a deque. Again and again look through the unused pairs for one that shares a number with either end and attach the other number there.

* Time: **O(n²)** — each round may scan all pairs to attach a few.
* Space: **O(n)** — the deque.

## Project layout

| Path | Contents |
|------|----------|
| `src/restore_array_from_pairs.hpp` | Solution |
| `tests/restore_array_from_pairs_test.cpp` | Tests |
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

* [v2-walk-from-an-end](../v2-walk-from-an-end/README.md): Walk from an end (`O(n)` time, `O(n)` space)
