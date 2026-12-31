# 462. Minimum Moves to Equal Array Elements II — v1: Sort and pair the ends

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Sorting &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-moves-to-equal-array-elements-ii/)

## Problem

One move adds or subtracts 1 from an element. Return the fewest moves that make all elements equal.

**Example**
```
[1,2,3]    → 2
[1,10,2,9] → 16
```

**Constraints**
* `1 <= n <= 10^5`, `-10^9 <= nums[i] <= 10^9`

## Approach: Sort and pair the ends

> In sorted order, the smallest and the largest number have to meet somewhere between them.

**No median needed.** Bringing the outer pair together costs their difference, wherever they meet in between. The same holds for the next pair, and all can meet in the middle.

* Time: **O(n log n)** — sorting.
* Space: **O(1)** — besides sorting.

## Project layout

| Path | Contents |
|------|----------|
| `src/equal_elements_by_steps.hpp` | Solution |
| `tests/equal_elements_by_steps_test.cpp` | Tests |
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

* [v2-quickselect-the-median](../v2-quickselect-the-median/README.md): Quickselect the median (`O(n)` time, `O(1)` space)
