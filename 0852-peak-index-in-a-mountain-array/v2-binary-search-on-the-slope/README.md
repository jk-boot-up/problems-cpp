# 852. Peak Index in a Mountain Array — v2: Binary search on the slope

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Binary Search &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/peak-index-in-a-mountain-array/)

## Problem

`arr` strictly increases then strictly decreases. Return the index of the peak in O(log n).

**Example**
```
[0,1,0] → 1,   [0,2,1,0] → 1,   [0,10,5,2] → 1
```

**Constraints**
* `3 <= arr.length <= 10^5`

## Approach: Binary search on the slope

> Binary search on the slope: if arr[mid] < arr[mid + 1] the peak is to the right, otherwise at mid or to the left.

**Follow the slope.** Same as Find Peak Element: move right while rising, otherwise move `hi` to `mid`.

* Time: **O(log n)** — binary search.
* Space: **O(1)** — two indices.

## Project layout

| Path | Contents |
|------|----------|
| `src/peak_index_in_mountain.hpp` | Solution |
| `tests/peak_index_in_mountain_test.cpp` | Tests |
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

* [v1-walk-up-the-mountain](../v1-walk-up-the-mountain/README.md): Walk up the mountain (`O(n)` time, `O(1)` space)
