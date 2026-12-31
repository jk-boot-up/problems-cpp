# 448. Find All Numbers Disappeared in an Array — v2: Sign marking in place

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Arrays & Hashing &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-all-numbers-disappeared-in-an-array/)

## Problem

`nums` has `n` values in `[1, n]`. Return every number in `[1, n]` that does not appear.

**Example**
```
[4,3,2,7,8,2,3,1] → [5,6],   [1,1] → [2]
```

**Constraints**
* `1 <= n <= 10^5`

**Follow-up:** no extra space (the output does not count).

## Approach: Sign marking in place

> Mark value v as seen by making nums[v−1] negative; indices left positive are the missing numbers.

**Signs as flags.** For each value `v = |nums[i]|`, make `nums[v-1]` negative. Afterwards, index `i` still positive means `i + 1` never
appeared. (We work on a copy so the input is untouched.)

* Time: **O(n)** — two passes.
* Space: **O(1)** — apart from the copy and output.

## Project layout

| Path | Contents |
|------|----------|
| `src/find_disappeared_numbers.hpp` | Solution |
| `tests/find_disappeared_numbers_test.cpp` | Tests |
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

* [v1-mark-the-numbers-in-a-table](../v1-mark-the-numbers-in-a-table/README.md): Mark the numbers in a table (`O(n)` time, `O(n)` space)
