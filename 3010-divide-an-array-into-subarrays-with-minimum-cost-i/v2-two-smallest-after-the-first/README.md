# 3010. Divide an Array Into Subarrays With Minimum Cost I — v2: Two smallest after the first

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Array &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/divide-an-array-into-subarrays-with-minimum-cost-i/)

## Problem

Divide `nums` into three consecutive non-empty parts. The cost of a part is its first element. Return the smallest total cost.

**Example**
```
[1,2,3,12] → 6
[5,4,3]    → 12
[10,3,1,1] → 12
```

**Constraints**
* `3 <= n <= 50`, `1 <= nums[i] <= 50`

## Approach: Two smallest after the first

> The first element is fixed; the other two parts can begin anywhere after it.

**Choose two starts.** Any two different positions after index 0 can be the starts of the second and third part. So add the two smallest of these elements.

* Time: **O(n)** — one pass.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/three_parts_minimum_cost.hpp` | Solution |
| `tests/three_parts_minimum_cost_test.cpp` | Tests |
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

* [v1-try-all-divisions](../v1-try-all-divisions/README.md): Try all divisions (`O(n²)` time, `O(1)` space)
