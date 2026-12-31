# 546. Remove Boxes — v1: Try every removal

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Multidimensional DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/remove-boxes/)

## Problem

In each round remove `k >= 1` neighbouring boxes of one colour for `k * k` points. Return the maximum total for removing all boxes.

**Example**
```
[1,3,2,2,2,3,4,3,1] → 23
[1,1,1]             → 9
```

**Constraints**
* `1 <= boxes.length <= 100`

## Approach: Try every removal

> Remove each group in turn and solve what is left.

**Brute force.** Every maximal group of equal boxes can go next. Recurse on the remaining boxes and take the best total.

* Time: **O(n!)** — the order of up to n groups.
* Space: **O(n²)** — one copy of the boxes per level.

## Project layout

| Path | Contents |
|------|----------|
| `src/remove_boxes.hpp` | Solution |
| `tests/remove_boxes_test.cpp` | Tests |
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

* [v2-interval-dp-with-a-carried-group](../v2-interval-dp-with-a-carried-group/README.md): Interval DP with a carried group (`O(n⁴)` time, `O(n³)` space)
