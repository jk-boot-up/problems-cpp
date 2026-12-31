# 324. Wiggle Sort II — v2: Fill from the largest with counters

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Sorting &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/wiggle-sort-ii/)

## Problem

Reorder `nums` in place so that `nums[0] < nums[1] > nums[2] < nums[3] …`. A solution always exists.

**Example**
```
[1,5,1,1,6,4] → [1,6,1,5,1,4]
[1,3,2,2,3,1] → [2,3,1,3,1,2]
```

**Constraints**
* `1 <= nums.length <= 5 * 10^4`, `0 <= nums[i] <= 5000`

## Approach: Fill from the largest with counters

> Write the values in falling order to the odd places first, then to the even ones.

**Keep equal values apart.** In falling order, the larger half goes to the odd places 1, 3, 5 …, the smaller half to 0, 2, 4 …. Copies of the median end up at the last odd and the first even places, which are never neighbours for a solvable input. Since values are at most 5000, counters give the falling order without sorting.

* Time: **O(n + V)** — `V` is the largest value, 5000.
* Space: **O(V)** — the counters.

## Project layout

| Path | Contents |
|------|----------|
| `src/wiggle_sort_two.hpp` | Solution |
| `tests/wiggle_sort_two_test.cpp` | Tests |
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

* [v1-sort-and-mix-two-halves](../v1-sort-and-mix-two-halves/README.md): Sort and mix two halves (`O(n log n)` time, `O(n)` space)
