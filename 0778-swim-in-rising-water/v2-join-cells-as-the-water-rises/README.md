# 778. Swim in Rising Water — v2: Join cells as the water rises

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Graph General &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/swim-in-rising-water/)

## Problem

`grid[i][j]` is the elevation of a cell in an `n × n` grid. At time `t` the water level is `t`, and you can swim between adjacent cells whose
elevations are both at most `t`. Return the least time to go from the top-left to the bottom-right.

**Example**
```
[[0,2],[1,3]] → 3
```

**Constraints**
* `1 <= n <= 50`; values are a permutation of `0 .. n²-1`.

## Approach: Join cells as the water rises

> Each time step floods exactly one cell; union-find joins it with wet neighbours.

**Union-find.** All heights from 0 to `n² - 1` occur once, so the cell for each time is known. After flooding a cell, join it with its wet neighbours. As soon as start and goal are in one group, the time is found.

* Time: **O(n² · α(n))** — four joins per cell; `α` is practically constant.
* Space: **O(n²)** — positions and parents.

## Project layout

| Path | Contents |
|------|----------|
| `src/swim_in_rising_water.hpp` | Solution |
| `tests/swim_in_rising_water_test.cpp` | Tests |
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

* [v1-try-every-water-level](../v1-try-every-water-level/README.md): Try every water level (`O(n⁴)` time, `O(n²)` space)
* [v3-min-heap-on-path-maximum](../v3-min-heap-on-path-maximum/README.md): Min-heap on path maximum (`O(n² log n)` time, `O(n²)` space)
