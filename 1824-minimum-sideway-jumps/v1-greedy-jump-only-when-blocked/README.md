# 1824. Minimum Sideway Jumps — v1: Greedy: jump only when blocked

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** 1D DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-sideway-jumps/)

## Problem

A frog starts in lane 2 of a road with three lanes and moves from point 0 to `n`. `obstacles[i]` is the lane blocked at point `i` (0 for none). It moves forward if the lane is free at the next point, and can jump to any free lane at the same point. Return the fewest side jumps.

**Example**
```
[0,1,2,3,0]   → 2
[0,1,1,3,3,0] → 0
[0,2,1,0,3,0] → 2
```

**Constraints**
* `1 <= n <= 5 * 10^5`

## Approach: Greedy: jump only when blocked

> Walk straight on until blocked, then change to the lane that stays free longest.

**As late as possible.** Without an obstacle ahead a jump never helps. When the next point is blocked, two lanes are left. Look ahead to see which of them is blocked first, and take the other one. The look-ahead ends where the next jump may become necessary, so it is linear overall.

* Time: **O(n)** — the frog's position and the look-ahead only advance together.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/min_sideway_jumps.hpp` | Solution |
| `tests/min_sideway_jumps_test.cpp` | Tests |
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

* [v2-three-running-costs](../v2-three-running-costs/README.md): Three running costs (`O(n)` time, `O(1)` space)
