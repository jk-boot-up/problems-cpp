# 1920. Build Array from Permutation — v1: New array

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Array &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/build-array-from-permutation/)

## Problem

`nums` is a permutation of `0 … n-1`. Return the array with `ans[i] = nums[nums[i]]`.

**Example**
```
[0,2,1,5,3,4] → [0,1,2,4,5,3]
[5,0,1,2,3,4] → [4,5,0,1,2,3]
```

**Constraints**
* `1 <= n <= 1000`; follow-up: no extra array

## Approach: New array

> Read twice and write the result into a second array.

**Direct translation.** The input stays unchanged, so nothing can be overwritten too early.

* Time: **O(n)** — one pass.
* Space: **O(n)** — the result array.

## Project layout

| Path | Contents |
|------|----------|
| `src/array_from_permutation.hpp` | Solution |
| `tests/array_from_permutation_test.cpp` | Tests |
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

* [v2-two-values-in-one-cell](../v2-two-values-in-one-cell/README.md): Two values in one cell (`O(n)` time, `O(1)` space)
