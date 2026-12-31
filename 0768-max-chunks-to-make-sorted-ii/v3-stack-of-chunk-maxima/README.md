# 768. Max Chunks To Make Sorted II — v3: Stack of chunk maxima

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Monotonic Stack &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/max-chunks-to-make-sorted-ii/)

## Problem

Split `arr` into as many chunks as possible so that sorting each chunk separately gives the sorted array. Return the number of chunks.

**Example**
```
[5,4,3,2,1] → 1
[2,1,3,4,4] → 4
```

**Constraints**
* `1 <= arr.length <= 2000`

## Approach: Stack of chunk maxima

> A smaller number merges all chunks whose maximum is larger.

**Maximum per chunk.** The stack holds the maxima of the chunks so far, in rising order. A number that is at least as large as the top starts its own chunk. A smaller one must come before all larger numbers, so every chunk with a larger maximum is joined; the joined chunk keeps the largest maximum.

* Time: **O(n)** — each element is pushed and popped at most once.
* Space: **O(n)** — the stack.

## Project layout

| Path | Contents |
|------|----------|
| `src/max_chunks_sorted.hpp` | Solution |
| `tests/max_chunks_sorted_test.cpp` | Tests |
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

* [v1-compare-with-the-sorted-array](../v1-compare-with-the-sorted-array/README.md): Compare with the sorted array (`O(n log n)` time, `O(n)` space)
* [v2-maximum-on-the-left-minimum-on-the-right](../v2-maximum-on-the-left-minimum-on-the-right/README.md): Maximum on the left, minimum on the right (`O(n)` time, `O(n)` space)
