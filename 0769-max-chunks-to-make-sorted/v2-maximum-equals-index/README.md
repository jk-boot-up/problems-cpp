# 769. Max Chunks To Make Sorted — v2: Maximum equals index

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Array &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/max-chunks-to-make-sorted/)

## Problem

`arr` is a permutation of `0 … n - 1`. Divide it into as many chunks as possible so that sorting each chunk separately sorts the whole array. Return their number.

**Example**
```
[4,3,2,1,0] → 1
[1,0,2,3,4] → 4
```

**Constraints**
* `1 <= n <= 10`

## Approach: Maximum equals index

> A chunk can end where the largest value so far equals the index.

**All needed values are there.** Up to index `i`, the first `i + 1` values are `0..i` exactly if their maximum is `i`. Then the rest can be handled separately, so a chunk ends here.

* Time: **O(n)** — one pass.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/max_chunks_to_sorted.hpp` | Solution |
| `tests/max_chunks_to_sorted_test.cpp` | Tests |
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

* [v1-monotonic-stack-of-chunk-maxima](../v1-monotonic-stack-of-chunk-maxima/README.md): Monotonic stack of chunk maxima (`O(n)` time, `O(n)` space)
