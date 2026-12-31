# 832. Flipping an Image — v1: New matrix

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Matrix &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/flipping-an-image/)

## Problem

Reverse each row of the binary matrix, then replace every 0 by 1 and every 1 by 0. Return the result.

**Example**
```
[[1,1,0],[1,0,1],[0,0,0]] → [[1,0,0],[0,1,0],[1,1,1]]
```

**Constraints**
* `1 <= n <= 20`

## Approach: New matrix

> Compute each cell of the result from the mirrored cell.

**Formula.** `out[r][c] = 1 - image[r][n - 1 - c]`. The input stays unchanged.

* Time: **O(n²)** — each cell once.
* Space: **O(n²)** — the new matrix.

## Project layout

| Path | Contents |
|------|----------|
| `src/flip_image.hpp` | Solution |
| `tests/flip_image_test.cpp` | Tests |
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

* [v2-swap-and-invert-together](../v2-swap-and-invert-together/README.md): Swap and invert together (`O(n²)` time, `O(1)` space)
