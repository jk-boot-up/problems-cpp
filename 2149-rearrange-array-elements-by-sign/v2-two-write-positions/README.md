# 2149. Rearrange Array Elements by Sign — v2: Two write positions

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Two Pointers &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/rearrange-array-elements-by-sign/)

## Problem

`nums` has equally many positive and negative numbers. Return an array that starts with a positive number and alternates the signs, keeping the order within each sign.

**Example**
```
[3,1,-2,-5,2,-4] → [3,-2,1,-5,2,-4]
[-1,1]           → [1,-1]
```

**Constraints**
* `2 <= nums.length <= 2 * 10^5`

## Approach: Two write positions

> Positive numbers go to the even places, negative ones to the odd places.

**Write directly.** One pointer starts at 0, the other at 1; both advance by two. Reading from left to right preserves the order.

* Time: **O(n)** — one pass.
* Space: **O(n)** — the result.

## Project layout

| Path | Contents |
|------|----------|
| `src/rearrange_by_sign.hpp` | Solution |
| `tests/rearrange_by_sign_test.cpp` | Tests |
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

* [v1-separate-then-merge](../v1-separate-then-merge/README.md): Separate, then merge (`O(n)` time, `O(n)` space)
