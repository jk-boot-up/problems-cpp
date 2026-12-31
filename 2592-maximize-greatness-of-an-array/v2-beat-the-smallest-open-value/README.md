# 2592. Maximize Greatness of an Array — v2: Beat the smallest open value

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Two Pointers &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximize-greatness-of-an-array/)

## Problem

Rearrange `nums` into `perm`. The greatness is the number of indices with `perm[i] > nums[i]`. Return the largest possible greatness.

**Example**
```
[1,3,5,2,1,3,1] → 4
[1,2,3,4]       → 3
```

**Constraints**
* `1 <= nums.length <= 10^5`

## Approach: Beat the smallest open value

> In sorted order, every number beats the smallest one that has not been beaten yet.

**Greedy matching.** Sort. `beaten` points to the smallest value without a larger partner. Go through all values: if one is larger than `nums[beaten]`, match them and move the pointer. Using a larger number than necessary would never help.

* Time: **O(n log n)** — sorting; the matching is one pass.
* Space: **O(1)** — besides sorting.

## Project layout

| Path | Contents |
|------|----------|
| `src/maximize_greatness.hpp` | Solution |
| `tests/maximize_greatness_test.cpp` | Tests |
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

* [v1-the-largest-frequency](../v1-the-largest-frequency/README.md): The largest frequency (`O(n)` time, `O(n)` space)
