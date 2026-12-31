# 1052. Grumpy Bookstore Owner — v2: Slide over the lost customers

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Sliding Window &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/grumpy-bookstore-owner/)

## Problem

In minute `i`, `customers[i]` people visit. They are unsatisfied if `grumpy[i] == 1`. Once, the owner can stay calm for `minutes` consecutive minutes. Return the largest number of satisfied customers.

**Example**
```
customers = [1,0,1,2,1,1,7,5], grumpy = [0,1,0,1,0,1,0,1], minutes = 3 → 16
customers = [1], grumpy = [0], minutes = 1                             → 1
```

**Constraints**
* `1 <= minutes <= n <= 2 * 10^4`

## Approach: Slide over the lost customers

> Customers in calm minutes are always satisfied; the window should win back as many of the others as possible.

**Separate the two groups.** Sum the customers of calm minutes. For grumpy minutes, slide a window of the given length and find the largest number of customers it can save.

* Time: **O(n)** — one pass.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/grumpy_bookstore_owner.hpp` | Solution |
| `tests/grumpy_bookstore_owner_test.cpp` | Tests |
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

* [v1-try-every-window](../v1-try-every-window/README.md): Try every window (`O(n²)` time, `O(1)` space)
