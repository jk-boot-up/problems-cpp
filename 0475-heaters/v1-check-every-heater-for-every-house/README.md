# 475. Heaters — v1: Check every heater for every house

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Two Pointers &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/heaters/)

## Problem

All heaters share one warming radius. Given the positions of `houses` and `heaters` on a line, return the smallest radius that warms every house.

**Example**
```
houses = [1,2,3],   heaters = [2]    → 1
houses = [1,2,3,4], heaters = [1,4]  → 1
houses = [1,5],     heaters = [2]    → 3
```

**Constraints**
* up to `3 * 10^4` houses and heaters

## Approach: Check every heater for every house

> Compute the distance to all heaters and keep the smallest.

**Direct definition.** The answer is the maximum over houses of the minimum over heaters of the distance.

* Time: **O(m · n)** — all pairs.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/heaters.hpp` | Solution |
| `tests/heaters_test.cpp` | Tests |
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

* [v2-binary-search-per-house](../v2-binary-search-per-house/README.md): Binary search per house (`O((m + n) log n)` time, `O(1)` space)
* [v3-sort-and-move-together](../v3-sort-and-move-together/README.md): Sort and move together (`O(m log m + n log n)` time, `O(1)` space)
