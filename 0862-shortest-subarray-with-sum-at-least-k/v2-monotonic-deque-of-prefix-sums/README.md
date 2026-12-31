# 862. Shortest Subarray with Sum at Least K — v2: Monotonic deque of prefix sums

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Queue &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/shortest-subarray-with-sum-at-least-k/)

## Problem

`nums` may contain negative numbers. Return the length of the shortest non-empty contiguous subarray with a sum of at least `k`, or -1.

**Example**
```
[1], k = 1      → 1
[1,2], k = 4    → -1
[2,-1,2], k = 3 → 3
```

**Constraints**
* `1 <= nums.length <= 10^5`, `1 <= k <= 10^9`

## Approach: Monotonic deque of prefix sums

> A start is useless once a later start has an equal or smaller prefix sum, and finished once it has matched.

**Two reasons to drop a start.** The sum of `i..j-1` is `p[j] - p[i]`. The deque holds possible starts with rising prefix sums. If the front already gives at least `k`, record the length and drop it, since later ends are only longer. At the back, drop starts whose prefix is at least `p[j]`: `j`
is a later and better start.

* Time: **O(n)** — each index enters and leaves the deque once.
* Space: **O(n)** — prefix sums and deque.

## Project layout

| Path | Contents |
|------|----------|
| `src/shortest_subarray_at_least_k.hpp` | Solution |
| `tests/shortest_subarray_at_least_k_test.cpp` | Tests |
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

* [v1-sum-from-every-start](../v1-sum-from-every-start/README.md): Sum from every start (`O(n²)` time, `O(1)` space)
