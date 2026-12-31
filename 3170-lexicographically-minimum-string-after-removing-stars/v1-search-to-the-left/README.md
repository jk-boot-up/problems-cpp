# 3170. Lexicographically Minimum String After Removing Stars — v1: Search to the left

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/lexicographically-minimum-string-after-removing-stars/)

## Problem

Each `*` removes itself and one smallest letter to its left. Choose the letters so that the remaining string is lexicographically smallest, and return it.

**Example**
```
"aaba*" → "aab"
"abc"   → "abc"
```

**Constraints**
* `1 <= s.length <= 10^5`; all stars can be removed

## Approach: Search to the left

> For each star, scan all letters before it.

**Simulation.** Walk left from the star and remember the smallest letter; with a strict comparison, the rightmost copy wins.

* Time: **O(n²)** — a scan per star.
* Space: **O(n)** — the character array.

## Project layout

| Path | Contents |
|------|----------|
| `src/clear_stars.hpp` | Solution |
| `src/string_utils.hpp` | Small string functions such as `split` and `join` |
| `tests/clear_stars_test.cpp` | Tests |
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

* [v2-one-stack-per-letter](../v2-one-stack-per-letter/README.md): One stack per letter (`O(26 · n)` time, `O(n)` space)
