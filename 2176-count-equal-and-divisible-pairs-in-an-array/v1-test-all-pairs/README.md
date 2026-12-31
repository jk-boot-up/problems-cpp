# 2176. Count Equal and Divisible Pairs in an Array — v1: Test all pairs

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Number Theory &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/count-equal-and-divisible-pairs-in-an-array/)

## Problem

Count the pairs `i < j` with `nums[i] == nums[j]` for which `i · j` is divisible by `k`.

**Example**
```
[3,1,2,2,2,1,3], k = 2 → 4
[1,2,3,4], k = 1       → 0
```

**Constraints**
* `1 <= nums.length <= 100`, values and `k` up to `100`

## Approach: Test all pairs

> Check both conditions for each pair.

**Brute force.** For 100 elements, fewer than 5000 pairs.

* Time: **O(n²)** — all pairs.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/equal_divisible_pairs.hpp` | Solution |
| `tests/equal_divisible_pairs_test.cpp` | Tests |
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

* [v2-group-by-common-divisor-with-k](../v2-group-by-common-divisor-with-k/README.md): Group by common divisor with k (`O(n · k)` time, `O(v · k)` space)
