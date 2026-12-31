# 228. Summary Ranges — v1: Single scan

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Intervals &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/summary-ranges/)

## Problem

`nums` is sorted and has no duplicates. Return the smallest sorted list of ranges that covers every number exactly. A range
`[a,b]` is written `"a->b"` if `a != b`, else `"a"`.

**Example 1**
```
Input:  nums = [0,1,2,4,5,7]
Output: ["0->2","4->5","7"]
```

**Example 2**
```
Input:  nums = [0,2,3,4,6,8,9]
Output: ["0","2->4","6","8->9"]
```

**Constraints**
* `0 <= nums.length <= 20`; values fit in 32-bit integers; sorted, unique.

## Approach: Single scan

> Walk the sorted unique values, extending a range while the next value is exactly one more.

**Grow each range.** Mark a range start `i`; advance `j` while `nums[j+1] == nums[j] + 1`. Emit the range and continue from `j + 1`.

* Time: **O(n)** — each value is visited once.
* Space: **O(1)** — apart from the output.

## Project layout

| Path | Contents |
|------|----------|
| `src/summary_ranges.hpp` | Solution |
| `tests/summary_ranges_test.cpp` | Tests |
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

* [v2-jump-to-the-end-of-each-run](../v2-jump-to-the-end-of-each-run/README.md): Jump to the end of each run (`O(r · log n)` time, `O(1)` space)
