# 1326. Minimum Number of Taps to Open to Water a Garden — v2: Greedy reach

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-number-of-taps-to-open-to-water-a-garden/)

## Problem

A garden runs from 0 to `n` with a tap at every integer point. Tap `i` waters `[i - ranges[i], i + ranges[i]]`. Return the minimum number of taps to open so the whole garden is watered, or
-1.

**Example**
```
n = 5, ranges = [3,4,1,1,0,0] → 1
n = 3, ranges = [0,0,0,0]     → -1
```

**Constraints**
* `1 <= n <= 10^4`, `0 <= ranges[i] <= 100`

## Approach: Greedy reach

> For each left end remember how far right a tap can reach, then jump greedily like in Jump Game II.

**Jump game in disguise.** `reach[l]` is the farthest right end among taps whose left end is `l`. Move along the garden, tracking the farthest reachable point. When the current tap's coverage
ends, open the tap that got that farthest point. If it does not get past the current point, there is a dry gap.

* Time: **O(n)** — two passes.
* Space: **O(n)** — the reach array.

## Project layout

| Path | Contents |
|------|----------|
| `src/min_taps_to_water_garden.hpp` | Solution |
| `tests/min_taps_to_water_garden_test.cpp` | Tests |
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

* [v1-dp-over-the-covered-length](../v1-dp-over-the-covered-length/README.md): DP over the covered length (`O(n · R)` time, `O(n)` space)
