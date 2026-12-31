# 1283. Find the Smallest Divisor Given a Threshold — v2: Binary search on the divisor

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Binary Search &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-the-smallest-divisor-given-a-threshold/)

## Problem

Choose a positive integer divisor, divide every element of `nums` by it rounding **up**, and add the results. Return the smallest divisor
for which this sum is at most `threshold`.

**Example**
```
nums = [1,2,5,9], threshold = 6 → 5   (1 + 1 + 1 + 2 = 5)
nums = [44,22,33,11,1], threshold = 5 → 44
```

**Constraints**
* `1 <= nums.length <= 5 * 10^4 <= threshold <= 10^6`, `1 <= nums[i] <= 10^6`

## Approach: Binary search on the divisor

> The rounded-up quotient sum only shrinks as the divisor grows, so binary search for the first divisor that fits.

**Monotone check.** A larger divisor never increases any `ceil(x / d)`, so the sum is non-increasing in `d`. Binary search `d` in
`1..max(nums)` (at `max`, every term is 1 and the sum is `n <= threshold`). `ceil(x / d)` is `(x + d - 1) / d`.

* Time: **O(n log M)** — `M = max(nums)`.
* Space: **O(1)**.

## Project layout

| Path | Contents |
|------|----------|
| `src/smallest_divisor.hpp` | Solution |
| `tests/smallest_divisor_test.cpp` | Tests |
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

* [v1-try-one-divisor-after-another](../v1-try-one-divisor-after-another/README.md): Try one divisor after another (`O(n · M)` time, `O(1)` space)
