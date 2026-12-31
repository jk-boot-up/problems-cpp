# 33. Search in Rotated Sorted Array — v2: Binary search on the sorted half

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Binary Search &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/search-in-rotated-sorted-array/)

## Problem

A sorted array of **distinct** integers was rotated at an unknown pivot (e.g. `[0,1,2,4,5,6,7]` → `[4,5,6,7,0,1,2]`). Return the index
of `target`, or `-1`, in O(log n).

**Example**
```
nums = [4,5,6,7,0,1,2]:  target 0 → 4,  target 3 → -1
```

**Constraints**
* `1 <= nums.length <= 5000`; values are distinct.

## Approach: Binary search on the sorted half

> One half around mid is always sorted; check whether the target lies inside that sorted half.

**Pick the sorted half.** If `nums[lo] <= nums[mid]`, the left half `lo..mid` is sorted: go left if the target lies in
`[nums[lo], nums[mid])`, otherwise go right. Otherwise the right half `mid..hi` is sorted: go right if the target lies in
`(nums[mid], nums[hi]]`, otherwise go left.

* Time: **O(log n)** — the range halves each step.
* Space: **O(1)** — a few indices.

## Project layout

| Path | Contents |
|------|----------|
| `src/search_rotated_array.hpp` | Solution |
| `tests/search_rotated_array_test.cpp` | Tests |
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

* [v1-find-the-rotation-first](../v1-find-the-rotation-first/README.md): Find the rotation first (`O(log n)` time, `O(1)` space)
