# 75. Sort Colors — v1: Count the colors

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Two Pointers &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/sort-colors/)

## Problem

`nums` holds only `0`, `1` and `2` (red, white, blue). Sort it **in place** so equal colours are adjacent in that order, without a
library sort.

**Example**
```
[2,0,2,1,1,0] → [0,0,1,1,2,2]
```

**Constraints**
* `1 <= n <= 300`

**Follow-up:** one pass, constant space.

## Approach: Count the colors

> Count 0, 1 and 2, then overwrite the array.

**Counting sort.** With only three different values, it is enough to know how often each one occurs. A second pass writes them in order.

* Time: **O(n)** — two passes.
* Space: **O(1)** — three counters.

## Project layout

| Path | Contents |
|------|----------|
| `src/sort_colors.hpp` | Solution |
| `tests/sort_colors_test.cpp` | Tests |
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

* [v2-dutch-national-flag](../v2-dutch-national-flag/README.md): Dutch national flag (`O(n)` time, `O(1)` space)
