# 1162. As Far from Land as Possible — v3: Two passes over the grid

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Graph BFS &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/as-far-from-land-as-possible/)

## Problem

In an `n × n` grid of `0` (water) and `1` (land), find a water cell whose Manhattan distance to the nearest land is as large as possible,
and return that distance. Return `-1` if there is no land or no water.

**Example**
```
[[1,0,1],[0,0,0],[1,0,1]] → 2
[[1,0,0],[0,0,0],[0,0,0]] → 4
```

**Constraints**
* `1 <= n <= 100`

## Approach: Two passes over the grid

> Distances come from the top left first, and from the bottom right afterwards.

**DP without a queue.** A shortest way to land can be split into steps up or left and steps down or right. The first pass uses the neighbours above and on the left, the second one those below and on the right. After both, every distance is correct.

* Time: **O(n²)** — two passes.
* Space: **O(n²)** — the distances.

## Project layout

| Path | Contents |
|------|----------|
| `src/as_far_from_land.hpp` | Solution |
| `tests/as_far_from_land_test.cpp` | Tests |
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

* [v1-compare-with-all-land-cells](../v1-compare-with-all-land-cells/README.md): Compare with all land cells (`O(n⁴)` time, `O(n²)` space)
* [v2-multi-source-bfs](../v2-multi-source-bfs/README.md): Multi-source BFS (`O(n²)` time, `O(n²)` space)
