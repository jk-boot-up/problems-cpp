# 453. Minimum Moves to Equal Array Elements — v1: Play the moves

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-moves-to-equal-array-elements/)

## Problem

In one move, increase `n - 1` elements of `nums` by 1. Return the minimum number of moves until all elements are equal.

**Example**
```
[1,2,3] → 3
[1,1,1] → 0
```

**Constraints**
* `1 <= n <= 10^5`, `-10^9 <= nums[i] <= 10^9`

## Approach: Play the moves

> Raise everything but the current maximum until all are equal.

**Simulation.** In the best strategy the left-out element is always a largest one. Repeat until minimum and maximum agree.

* Time: **O(n · M)** — `M` moves, up to n · (max − min).
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/min_moves_equal.hpp` | Solution |
| `tests/min_moves_equal_test.cpp` | Tests |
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

* [v2-sort-and-add-differences](../v2-sort-and-add-differences/README.md): Sort and add differences (`O(n log n)` time, `O(1)` space)
* [v3-lower-one-instead-of-raising-the-rest](../v3-lower-one-instead-of-raising-the-rest/README.md): Lower one instead of raising the rest (`O(n)` time, `O(1)` space)
