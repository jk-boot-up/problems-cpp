# 1358. Number of Substrings Containing All Three Characters — v1: Extend from every start

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Sliding Window &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/number-of-substrings-containing-all-three-characters/)

## Problem

`s` consists of `a`, `b` and `c`. Return how many substrings contain each of the three letters at least once.

**Example**
```
"abcabc" → 10
"aaacb"  → 3
"abc"    → 1
```

**Constraints**
* `3 <= s.length <= 5 * 10^4`

## Approach: Extend from every start

> For each start, find the first end with all three letters; all longer ones count too.

**Shortest valid end.** Once the substring from `i` to `j` has all letters, every extension has them as well: `n - j` substrings.

* Time: **O(n²)** — a scan per start.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/substrings_with_all_three.hpp` | Solution |
| `tests/substrings_with_all_three_test.cpp` | Tests |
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

* [v2-last-position-of-each-letter](../v2-last-position-of-each-letter/README.md): Last position of each letter (`O(n)` time, `O(1)` space)
