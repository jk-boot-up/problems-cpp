# 1861. Rotating the Box — v1: Rotate, then let stones fall

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Matrix &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/rotating-the-box/)

## Problem

A box is a grid of stones `#`, fixed obstacles `*` and empty cells `.`. It is turned 90° clockwise and the stones fall until they hit an obstacle, another stone or the bottom. Return the new `n x m` grid.

**Example**
```
[["#",".","#"]]                      → [["."],["#"],["#"]]
[["#",".","*","."],["#","#","*","."]] → [["#","."],["#","#"],["*","*"],[".","."]]
```

**Constraints**
* `1 <= m, n <= 500`

## Approach: Rotate, then let stones fall

> Turn the grid first and simulate gravity cell by cell.

**Two separate steps.** Copy every cell to its rotated place. Then go from the bottom row up and move each stone down while the cell below is empty.

* Time: **O(m · n²)** — a stone may fall through all n rows.
* Space: **O(1)** — besides the output.

## Project layout

| Path | Contents |
|------|----------|
| `src/rotating_the_box.hpp` | Solution |
| `tests/rotating_the_box_test.cpp` | Tests |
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

* [v2-write-each-stone-where-it-lands](../v2-write-each-stone-where-it-lands/README.md): Write each stone where it lands (`O(m · n)` time, `O(1)` space)
