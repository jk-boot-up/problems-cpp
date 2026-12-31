# 881. Boats to Save People — v2: Count the weights

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/boats-to-save-people/)

## Problem

Each boat carries at most two people with total weight at most `limit` (every person weighs at most `limit`). Return the minimum number of
boats.

**Example**
```
people = [1,2], limit = 3 → 1,   [3,2,2,1], limit = 3 → 3,   [3,5,3,4], limit = 5 → 4
```

**Constraints**
* `1 <= people.length <= 5 * 10^4`

## Approach: Count the weights

> Counting sort replaces the comparison sort before the same pairing.

**Weights as indices.** No person is heavier than `limit`, so one counter per weight is enough. The two pointers move over weights instead of persons: the heaviest one takes the lightest one along if both fit.

* Time: **O(n + limit)** — counting, and each pointer moves over all weights once.
* Space: **O(limit)** — the counters.

## Project layout

| Path | Contents |
|------|----------|
| `src/boats_to_save_people.hpp` | Solution |
| `tests/boats_to_save_people_test.cpp` | Tests |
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

* [v1-sort-two-pointers](../v1-sort-two-pointers/README.md): Sort + two pointers (`O(n log n)` time, `O(log n)` space)
