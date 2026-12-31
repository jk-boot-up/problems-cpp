# 1482. Minimum Number of Days to Make m Bouquets — v1: Try the bloom days in order

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Binary Search &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-number-of-days-to-make-m-bouquets/)

## Problem

Flower `i` blooms on day `bloomDay[i]`. A bouquet needs `k` neighbouring flowers. Return the first day on which `m` bouquets can be made, or -1 if that is impossible.

**Example**
```
[1,10,3,10,2], m = 3, k = 1      → 3
[1,10,3,10,2], m = 3, k = 2      → -1
[7,7,7,7,12,7,7], m = 2, k = 3   → 12
```

**Constraints**
* `1 <= n <= 10^5`, `1 <= bloomDay[i] <= 10^9`

## Approach: Try the bloom days in order

> Only bloom days matter: sort them and test one after another.

**Linear search.** The number of bouquets changes only on a day when something blooms. Test these days from the earliest on.

* Time: **O(n²)** — up to n days, each checked in O(n).
* Space: **O(n)** — the sorted days.

## Project layout

| Path | Contents |
|------|----------|
| `src/days_for_bouquets.hpp` | Solution |
| `tests/days_for_bouquets_test.cpp` | Tests |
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

* [v2-binary-search-on-the-day](../v2-binary-search-on-the-day/README.md): Binary search on the day (`O(n log D)` time, `O(1)` space)
