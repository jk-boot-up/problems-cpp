# 746. Min Cost Climbing Stairs — v3: Two rolling values

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** 1D DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/min-cost-climbing-stairs/)

## Problem

`cost[i]` is the price of stepping off stair `i`; from there you climb 1 or 2 stairs. You may start at stair 0 or 1. Return the minimum cost
to reach the top (just past the last stair).

**Example**
```
[10,15,20] → 15,   [1,100,1,1,1,100,1,1,100,1] → 6
```

**Constraints**
* `2 <= cost.length <= 1000`

## Approach: Two rolling values

> Reaching step i costs the cheaper of coming from i−1 or i−2, plus what you pay to leave that step.

**DP.** `reach(i) = min(reach(i-1) + cost[i-1], reach(i-2) + cost[i-2])` with `reach(0) = reach(1) = 0`; answer `reach(n)`.

* Time: **O(n)** — one pass.
* Space: **O(1)** — two values.

## Project layout

| Path | Contents |
|------|----------|
| `src/min_cost_climbing_stairs.hpp` | Solution |
| `tests/min_cost_climbing_stairs_test.cpp` | Tests |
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

* [v1-recursion](../v1-recursion/README.md): Recursion (`O(2ⁿ)` time, `O(n)` space)
* [v2-table](../v2-table/README.md): Table (`O(n)` time, `O(n)` space)
