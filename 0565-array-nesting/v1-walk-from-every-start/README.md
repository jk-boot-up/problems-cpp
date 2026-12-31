# 565. Array Nesting — v1: Walk from every start

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Array &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/array-nesting/)

## Problem

`nums` is a permutation of `0..n-1`. Starting at `k`, build `s[k] = {nums[k], nums[nums[k]], …}` until a value repeats. Return the size of
the largest `s[k]`.

**Example**
```
[5,4,0,3,1,6,2] → 4   (0 → 5 → 6 → 2 → 0)
[0,1,2]         → 1
```

**Constraints**
* `1 <= nums.length <= 10^5`

## Approach: Walk from every start

> Follow the numbers from each index until the start is reached again.

**Brute force.** The array is a permutation, so every way returns to its start. All indices of the same circle find the same length.

* Time: **O(n²)** — for one large circle.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/array_nesting.hpp` | Solution |
| `tests/array_nesting_test.cpp` | Tests |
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

* [v2-walk-each-cycle-once](../v2-walk-each-cycle-once/README.md): Walk each cycle once (`O(n)` time, `O(n)` space)
