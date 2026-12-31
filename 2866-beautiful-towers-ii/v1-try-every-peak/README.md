# 2866. Beautiful Towers II — v1: Try every peak

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Monotonic Stack &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/beautiful-towers-ii/)

## Problem

Build `n` towers with heights between 1 and `maxHeights[i]`. They must form a mountain: never falling up to a peak, never rising after it. Return the largest possible sum of heights.

**Example**
```
[5,3,4,1,1]   → 13   (5,3,3,1,1)
[6,5,3,9,2,7] → 22   (3,3,3,9,2,2)
[3,2,5,5,2,3] → 18   (2,2,5,5,2,2)
```

**Constraints**
* up to `10^5` towers, heights up to `10^9`

## Approach: Try every peak

> Go down from each possible peak to both sides.

**Brute force.** For a fixed peak, every tower gets the smallest limit between itself and the peak.

* Time: **O(n²)** — `n` peaks with `n` towers each.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/beautiful_towers.hpp` | Solution |
| `tests/beautiful_towers_test.cpp` | Tests |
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

* [v2-best-slope-from-both-sides](../v2-best-slope-from-both-sides/README.md): Best slope from both sides (`O(n)` time, `O(n)` space)
