# 715. Range Module — v2: Disjoint ranges in a sorted map

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Design &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/range-module/)

## Problem

Track half-open ranges of numbers: `addRange(l, r)` tracks `[l, r)`, `removeRange(l, r)` stops tracking it, and `queryRange(l, r)` returns whether every number in `[l, r)` is tracked.

**Example**
```
addRange(10, 20), removeRange(14, 16)
queryRange(10, 14) → true, queryRange(13, 15) → false, queryRange(16, 17) → true
```

**Constraints**
* `1 <= l < r <= 10^9`, up to `10^4` calls

## Approach: Disjoint ranges in a sorted map

> Keep merged ranges sorted by start; each operation touches only the neighbours it overlaps.

**std::map from start to end.** The stored ranges never touch. *Query*: the range with the largest start at most `l` must reach to `r`. *Add*: extend `l` and `r` by the overlapping or touching ranges and replace all of them by one. *Remove*: cut off what sticks out on both sides and delete the rest.

* Time: **O(k log n)** — per call, `k` ranges are replaced; each added range is deleted only once, so O(log n) on average.
* Space: **O(n)** — the ranges.

## Project layout

| Path | Contents |
|------|----------|
| `src/range_module.hpp` | Solution |
| `tests/range_module_test.cpp` | Tests |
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

* [v1-list-of-ranges](../v1-list-of-ranges/README.md): List of ranges (`O(n)` time, `O(n)` space)
