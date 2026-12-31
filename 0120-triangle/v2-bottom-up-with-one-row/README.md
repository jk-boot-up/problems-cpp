# 120. Triangle — v2: Bottom-up with one row

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Multidimensional DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/triangle/)

## Problem

Given a `triangle` of numbers, return the minimum path sum from top to bottom. From row `i`, index `j`, you may move to index `j` or
`j + 1` of the next row.

**Example**
```
   2
  3 4
 6 5 7
4 1 8 3
Output: 11   (2 + 3 + 5 + 1)
```

**Constraints**
* `1 <= triangle.length <= 200`

**Follow-up:** O(n) extra space, n = number of rows.

## Approach: Bottom-up with one row

> Work from the bottom row up: each cell adds the cheaper of the two cells below it.

**Bottom-up.** Copy the last row into `best`. For each row going up, `best[j] = row[j] + min(best[j], best[j + 1])`. Then `best[0]` is the answer.

* Time: **O(n²)** — every cell is processed once.
* Space: **O(n)** — one row of partial sums.

## Project layout

| Path | Contents |
|------|----------|
| `src/triangle.hpp` | Solution |
| `tests/triangle_test.cpp` | Tests |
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
