# 974. Subarray Sums Divisible by K — v2: Prefix remainders

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Prefix Sum &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/subarray-sums-divisible-by-k/)

## Problem

Return the number of non-empty contiguous subarrays whose sum is divisible by `k`.

**Example**
```
[4,5,0,-2,-3,1], k = 5 → 7
[5], k = 9             → 0
```

**Constraints**
* `1 <= nums.length <= 3 * 10^4`, `2 <= k <= 10^4`

## Approach: Prefix remainders

> Two prefix sums with the same remainder enclose a sum divisible by k.

**Equal remainders.** `(p[j] - p[i]) % k == 0` exactly if both prefixes have the same remainder. Count remainders while scanning; each earlier prefix with the current remainder adds one subarray. In C++, `%` can be negative, so add `k` and take the remainder once more.

* Time: **O(n)** — one pass.
* Space: **O(k)** — a counter per remainder.

## Project layout

| Path | Contents |
|------|----------|
| `src/subarrays_divisible_by_k.hpp` | Solution |
| `tests/subarrays_divisible_by_k_test.cpp` | Tests |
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

* [v1-all-subarrays](../v1-all-subarrays/README.md): All subarrays (`O(n²)` time, `O(1)` space)
