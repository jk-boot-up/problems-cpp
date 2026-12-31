# 930. Binary Subarrays With Sum — v1: All subarrays

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Sliding Window &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/binary-subarrays-with-sum/)

## Problem

Return how many non-empty subarrays of a binary array have the sum `goal`.

**Example**
```
[1,0,1,0,1], goal = 2 → 4
[0,0,0,0,0], goal = 0 → 15
```

**Constraints**
* `1 <= nums.length <= 3 * 10^4`

## Approach: All subarrays

> Extend every start and count the matching sums.

**Brute force.** For each start, add elements one by one; stop once the sum is larger than `goal`.

* Time: **O(n²)** — all start and end pairs.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/binary_subarrays_with_sum.hpp` | Solution |
| `tests/binary_subarrays_with_sum_test.cpp` | Tests |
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

* [v2-prefix-sums](../v2-prefix-sums/README.md): Prefix sums (`O(n)` time, `O(n)` space)
* [v3-at-most-goal-minus-at-most-goal-1](../v3-at-most-goal-minus-at-most-goal-1/README.md): At most goal minus at most goal − 1 (`O(n)` time, `O(1)` space)
