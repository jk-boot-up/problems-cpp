# 2551. Put Marbles in Bags — v1: DP over bags

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/put-marbles-in-bags/)

## Problem

Split `weights` into `k` non-empty contiguous bags. A bag from `i` to `j` costs `weights[i] + weights[j]`; the score is the sum of all costs. Return the difference between the largest and the smallest possible score.

**Example**
```
[1,3,5,1], k = 2 → 4
[1,3], k = 2     → 0
```

**Constraints**
* `1 <= k <= weights.length <= 10^5`

## Approach: DP over bags

> Compute the smallest and largest score for every prefix and number of bags.

**Try the last bag.** The best score for the first `j` marbles in `b` bags is the best over the start `i` of the last bag. Do this once for the minimum and once for the maximum.

* Time: **O(k · n²)** — each bag count, end and start.
* Space: **O(n)** — one row for each bag count, replaced as it grows.

## Project layout

| Path | Contents |
|------|----------|
| `src/put_marbles_in_bags.hpp` | Solution |
| `tests/put_marbles_in_bags_test.cpp` | Tests |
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

* [v2-sort-the-cut-costs](../v2-sort-the-cut-costs/README.md): Sort the cut costs (`O(n log n)` time, `O(n)` space)
