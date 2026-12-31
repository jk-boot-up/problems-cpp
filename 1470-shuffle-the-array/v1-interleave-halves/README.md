# 1470. Shuffle the Array — v1: Interleave halves

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Array &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/shuffle-the-array/)

## Problem

Given `nums = [x1,…,xn,y1,…,yn]`, return `[x1,y1,x2,y2,…,xn,yn]`.

**Example**
```
nums = [2,5,1,3,4,7], n = 3 → [2,3,5,4,1,7]
```

**Constraints**
* `1 <= n <= 500`

## Approach: Interleave halves

> Element i of the first half and element i of the second half go to positions 2i and 2i + 1.

**Direct placement.** `out[2i] = nums[i]` and `out[2i + 1] = nums[n + i]`.

* Time: **O(n)** — one step per number.
* Space: **O(n)** — the output.

## Project layout

| Path | Contents |
|------|----------|
| `src/shuffle_the_array.hpp` | Solution |
| `tests/shuffle_the_array_test.cpp` | Tests |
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

* [v2-two-numbers-in-one-place](../v2-two-numbers-in-one-place/README.md): Two numbers in one place (`O(n)` time, `O(1)` space)
