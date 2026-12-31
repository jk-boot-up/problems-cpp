# 1865. Finding Pairs With a Certain Sum — v1: Compare all pairs

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Design &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/finding-pairs-with-a-certain-sum/)

## Problem

`add(index, val)` increases `nums2[index]` by `val`. `count(tot)` returns the number of pairs `(i, j)` with `nums1[i] + nums2[j] == tot`.

**Example**
```
nums1 = [1,1,2,2,2,3], nums2 = [1,4,5,2,5,4]
count(7) → 8, add(3,2), count(8) → 2, count(4) → 1
```

**Constraints**
* `nums1` up to `1000`, `nums2` up to `10^5` elements; up to `1000` calls of each method

## Approach: Compare all pairs

> Store only the arrays and count pairs directly.

**Brute force.** `add` changes one element; `count` tests every pair.

* Time: **O(m · n)** — per `count`; `add` takes O(1).
* Space: **O(1)** — besides the given arrays.

## Project layout

| Path | Contents |
|------|----------|
| `src/find_sum_pairs.hpp` | Solution |
| `tests/find_sum_pairs_test.cpp` | Tests |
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

* [v2-count-the-values-of-the-larger-array](../v2-count-the-values-of-the-larger-array/README.md): Count the values of the larger array (`O(m)` time, `O(n)` space)
