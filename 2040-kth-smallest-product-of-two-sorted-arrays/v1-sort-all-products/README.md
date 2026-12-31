# 2040. Kth Smallest Product of Two Sorted Arrays — v1: Sort all products

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Binary Search &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/kth-smallest-product-of-two-sorted-arrays/)

## Problem

Both arrays are sorted and may contain negative numbers. Return the `k`-th smallest of all products `nums1[i] * nums2[j]` (`k` starts at 1).

**Example**
```
[2,5], [3,4], k = 2                → 8
[-4,-2,0,3], [2,4], k = 6          → 0
[-2,-1,0,1,2], [-3,-1,2,4,5], k = 3 → -6
```

**Constraints**
* up to `5 * 10^4` numbers each, values from `-10^5` to `10^5`

## Approach: Sort all products

> Compute every product and sort.

**Brute force.** Simple and correct, but with two large arrays there are billions of products.

* Time: **O(n · m · log(n · m))** — sorting all products.
* Space: **O(n · m)** — all products.

## Project layout

| Path | Contents |
|------|----------|
| `src/kth_product.hpp` | Solution |
| `tests/kth_product_test.cpp` | Tests |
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

* [v2-search-the-value](../v2-search-the-value/README.md): Search the value (`O(n · log m · log R)` time, `O(1)` space)
