# 1963. Minimum Number of Swaps to Make the String Balanced — v2: Count unmatched brackets

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-number-of-swaps-to-make-the-string-balanced/)

## Problem

`s` has as many `[` as `]`. You may swap any two characters. Return the minimum number of swaps to make it balanced.

**Example**
```
"][]["   → 1
"]]][[[" → 2
"[]"     → 0
```

**Constraints**
* `2 <= n <= 10^6`

## Approach: Count unmatched brackets

> After removing all matched pairs only ]]]…[[[ is left, and one swap repairs two pairs.

**What is left over.** Count open brackets; a `]` without an open one is unmatched. With `u` unmatched closing brackets the rest looks like `]…][…[`. Swapping the first `]` with the last `[` fixes two of them, so `(u + 1) / 2` swaps are needed.

* Time: **O(n)** — one pass.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/min_swaps_balanced.hpp` | Solution |
| `tests/min_swaps_balanced_test.cpp` | Tests |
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

* [v1-perform-the-swaps](../v1-perform-the-swaps/README.md): Perform the swaps (`O(n)` time, `O(n)` space)
