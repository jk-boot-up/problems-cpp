# 165. Compare Version Numbers — v2: Revision-wise parsing

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Two Pointers &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/compare-version-numbers/)

## Problem

Compare two version strings made of revisions separated by dots. Revisions compare as integers (leading zeros ignored); a missing revision
counts as 0. Return `-1`, `0` or `1`.

**Example**
```
"1.2", "1.10" → -1,   "1.01", "1.001" → 0,   "1.0", "1.0.0.0" → 0
```

**Constraints**
* `1 <= length <= 500`; revisions fit in 32 bits.

## Approach: Revision-wise parsing

> Compare revision by revision as integers, treating missing revisions as 0.

**Two pointers.** Parse the next revision of each string digit by digit (0 if exhausted) and compare; continue while either string has
characters left.

* Time: **O(m + n)** — each character once.
* Space: **O(1)** — no splitting.

## Project layout

| Path | Contents |
|------|----------|
| `src/compare_version_numbers.hpp` | Solution |
| `tests/compare_version_numbers_test.cpp` | Tests |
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

* [v1-split-at-the-points](../v1-split-at-the-points/README.md): Split at the points (`O(m + n)` time, `O(m + n)` space)
