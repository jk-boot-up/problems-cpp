# 1703. Minimum Adjacent Swaps for K Consecutive Ones — v1: Add up every window

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Sliding Window &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-adjacent-swaps-for-k-consecutive-ones/)

## Problem

`nums` contains only 0 and 1. A move swaps two neighbours. Return the fewest moves so that `k` ones stand next to each other.

**Example**
```
[1,0,0,1,0,1], k = 2     → 1
[1,0,0,0,0,0,1,1], k = 3 → 5
[1,1,0,1], k = 2         → 0
```

**Constraints**
* `1 <= nums.length <= 10^5`, `1 <= k <= number of ones`

## Approach: Add up every window

> For each group of k neighbouring ones, add the distances to the middle one.

**Without prefix sums.** The middle one stays; the others move next to it. A one that is `d` ranks away saves `d` steps, because its target is `d` cells from the middle.

* Time: **O(n · k)** — `k` distances per window.
* Space: **O(n)** — the positions.

## Project layout

| Path | Contents |
|------|----------|
| `src/consecutive_ones.hpp` | Solution |
| `tests/consecutive_ones_test.cpp` | Tests |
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

* [v2-median-with-prefix-sums](../v2-median-with-prefix-sums/README.md): Median with prefix sums (`O(n)` time, `O(n)` space)
