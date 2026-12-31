# 3459. Length of Longest V-Shaped Diagonal Segment — v1: Try every turning point

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Multidimensional DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/length-of-longest-v-shaped-diagonal-segment/)

## Problem

A segment starts at a cell with 1 and continues diagonally with `2, 0, 2, 0, …`. It may turn once by 90 degrees clockwise to another diagonal direction. Return the length of the longest one, or 0.

**Example**
```
[[2,2,1,2,2],[2,0,2,2,0],[2,0,1,1,0],[1,0,2,2,2],[2,0,0,2,2]] → 5
[[1,2,2,2,2],[2,2,2,2,0],[2,0,0,0,0],[0,0,2,2,2],[2,0,0,2,0]] → 5
[[1]]                                                         → 1
```

**Constraints**
* `1 <= n, m <= 500`, values 0, 1 and 2

## Approach: Try every turning point

> For each start and direction, turn after every possible number of steps and measure.

**Two arms.** Walk along the first arm. At each of its cells, measure the second arm clockwise from there. The same arms are measured again for other starts.

* Time: **O(n · m · L²)** — `L` is the length of a diagonal: up to `L` turning points with arms up to `L`.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/v_shaped_diagonal.hpp` | Solution |
| `tests/v_shaped_diagonal_test.cpp` | Tests |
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

* [v2-memoize-position-direction-and-turn](../v2-memoize-position-direction-and-turn/README.md): Memoize position, direction and turn (`O(n · m)` time, `O(n · m)` space)
