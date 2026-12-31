# 354. Russian Doll Envelopes — v2: Sort, then longest increasing subsequence

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Binary Search &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/russian-doll-envelopes/)

## Problem

`envelopes[i] = [w, h]`. One envelope fits into another only if both its width and its height are strictly smaller (no rotation). Return the most
envelopes that can be nested.

**Example**
```
[[5,4],[6,4],[6,7],[2,3]] → 3   ([2,3] → [5,4] → [6,7])
[[1,1],[1,1],[1,1]]       → 1
```

**Constraints**
* `1 <= envelopes.length <= 10^5`

## Approach: Sort, then longest increasing subsequence

> Sort by width, and by falling height for equal widths; the answer is the longest increasing run of heights.

**Reduce to one dimension.** After sorting by width, only heights matter. Envelopes of equal width must not nest, and listing their heights in *descending* order
makes that impossible in an increasing subsequence. Then run the classic LIS: `tails[k]` is the smallest height that ends a chain of length `k + 1`,
and each height replaces the first tail that is not smaller.

* Time: **O(n log n)** — sorting, then a binary search each.
* Space: **O(n)** — the tails.

## Project layout

| Path | Contents |
|------|----------|
| `src/russian_doll_envelopes.hpp` | Solution |
| `tests/russian_doll_envelopes_test.cpp` | Tests |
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

* [v1-quadratic-dp](../v1-quadratic-dp/README.md): Quadratic DP (`O(n²)` time, `O(n)` space)
