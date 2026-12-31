# 1010. Pairs of Songs With Total Durations Divisible by 60 — v1: Check all pairs

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Counting &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/pairs-of-songs-with-total-durations-divisible-by-60/)

## Problem

Return the number of pairs `i < j` for which `time[i] + time[j]` is divisible by 60.

**Example**
```
[30,20,150,100,40] → 3
[60,60,60]         → 3
```

**Constraints**
* `1 <= time.length <= 6 * 10^4`, `1 <= time[i] <= 500`

## Approach: Check all pairs

> Add every two durations and test the sum.

**Brute force.** Two nested loops over `i < j`.

* Time: **O(n²)** — all pairs.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/pairs_divisible_by60.hpp` | Solution |
| `tests/pairs_divisible_by60_test.cpp` | Tests |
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

* [v2-count-remainders](../v2-count-remainders/README.md): Count remainders (`O(n)` time, `O(1)` space)
