# 407. Trapping Rain Water II — v1: Lower the level until stable

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Heap &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/trapping-rain-water-ii/)

## Problem

`heightMap[r][c]` is the height of a cell in a grid. Return how much water it can hold after rain.

**Example**
```
[[1,4,3,1,3,2],[3,2,1,3,2,4],[2,3,3,2,3,1]]                        → 4
[[3,3,3,3,3],[3,2,2,2,3],[3,2,1,2,3],[3,2,2,2,3],[3,3,3,3,3]]      → 10
```

**Constraints**
* `1 <= m, n <= 200`

## Approach: Lower the level until stable

> Fill everything to the top, then let water run off until nothing changes.

**Relaxation.** Start inner cells at an unlimited level and border cells at their height. A cell's level is `max(height, lowest neighbouring level)`. Repeat sweeps until no level drops.

* Time: **O((m · n)²)** — up to m · n sweeps in the worst case.
* Space: **O(m · n)** — the levels.

## Project layout

| Path | Contents |
|------|----------|
| `src/trapping_rain_water_ii.hpp` | Solution |
| `tests/trapping_rain_water_ii_test.cpp` | Tests |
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

* [v2-flood-from-the-lowest-border](../v2-flood-from-the-lowest-border/README.md): Flood from the lowest border (`O(m · n · log(m · n))` time, `O(m · n)` space)
