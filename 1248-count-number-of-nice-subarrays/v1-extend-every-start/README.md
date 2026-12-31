# 1248. Count Number of Nice Subarrays — v1: Extend every start

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Sliding Window &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/count-number-of-nice-subarrays/)

## Problem

Return the number of contiguous subarrays with exactly `k` odd numbers.

**Example**
```
[1,1,2,1,1], k = 3           → 2
[2,4,6], k = 1               → 0
[2,2,2,1,2,2,1,2,2,2], k = 2 → 16
```

**Constraints**
* `1 <= nums.length <= 50000`, `1 <= k <= nums.length`

## Approach: Extend every start

> Count odd numbers from each start.

**Brute force.** Extend each start to the right; every end with exactly `k` odd numbers counts, and more than `k` ends the search.

* Time: **O(n²)** — every start and end.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/nice_subarrays.hpp` | Solution |
| `tests/nice_subarrays_test.cpp` | Tests |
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

* [v2-prefix-counts-of-odd-numbers](../v2-prefix-counts-of-odd-numbers/README.md): Prefix counts of odd numbers (`O(n)` time, `O(n)` space)
* [v3-window-with-a-count-of-starts](../v3-window-with-a-count-of-starts/README.md): Window with a count of starts (`O(n)` time, `O(1)` space)
