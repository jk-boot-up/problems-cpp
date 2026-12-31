# 462. Minimum Moves to Equal Array Elements II — v2: Quickselect the median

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

## Approach: Quickselect the median

> The best common value is the median, which can be found without sorting everything.

**Why the median.** Moving the target by 1 changes the distance to every number by 1. As long as more numbers lie on one side, it pays to move there. Quickselect partitions the array around a pivot (into smaller, equal, larger) and continues only on the side with the middle position.

* Time: **O(n)** — expected, with a random pivot.
* Space: **O(1)** — in place.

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

* [v1-sort-and-pair-the-ends](../v1-sort-and-pair-the-ends/README.md): Sort and pair the ends (`O(n log n)` time, `O(1)` space)
