# 1653. Minimum Deletions to Make String Balanced — v1: Try every border

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** String &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-deletions-to-make-string-balanced/)

## Problem

A string of `a` and `b` is balanced if no `b` stands before an `a`. Return the fewest deletions that make `s` balanced.

**Example**
```
"aababbab" → 2
"bbaaaaabb" → 2
```

**Constraints**
* `1 <= s.length <= 10^5`

## Approach: Try every border

> Choose where the a part ends and count the wrong letters on both sides.

**Brute force.** For a border `k`, delete each `b` before it and each `a` after it.

* Time: **O(n²)** — `n + 1` borders, one scan each.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/min_deletions_balanced.hpp` | Solution |
| `tests/min_deletions_balanced_test.cpp` | Tests |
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

* [v2-prefix-and-suffix-counts](../v2-prefix-and-suffix-counts/README.md): Prefix and suffix counts (`O(n)` time, `O(n)` space)
* [v3-delete-this-a-or-all-b-before-it](../v3-delete-this-a-or-all-b-before-it/README.md): Delete this a, or all b before it (`O(n)` time, `O(1)` space)
