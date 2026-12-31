# 769. Max Chunks To Make Sorted — v1: Monotonic stack of chunk maxima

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

## Approach: Monotonic stack of chunk maxima

> Keep the maximum of each chunk; a smaller value merges chunks.

**General method.** A new value starts its own chunk. If earlier chunks have a larger maximum, the value must move in front of them, so all these chunks are merged into one with the largest maximum. This also works for arbitrary numbers with duplicates.

* Time: **O(n)** — each chunk is pushed and removed once.
* Space: **O(n)** — the stack.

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

* [v2-maximum-equals-index](../v2-maximum-equals-index/README.md): Maximum equals index (`O(n)` time, `O(1)` space)
