# 991. Broken Calculator — v2: Work backwards from the target

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/broken-calculator/)

## Problem

A calculator shows `startValue`. It can only double the number or subtract 1. Return the fewest operations to reach `target`.

**Example**
```
2 → 3 : 2   (2, 4, 3)
5 → 8 : 2   (5, 4, 8)
3 → 10: 3   (3, 6, 5, 10)
```

**Constraints**
* `1 <= startValue, target <= 10^9`

## Approach: Work backwards from the target

> Backwards, halving is only possible for even numbers, so there is almost no choice.

**Reverse the operations.** From the target, one can add 1 or halve an even number. While it is larger than the start: an odd number must be increased; an even one should be halved at once, because adding twice before halving is never better than halving and adding once. When it is not larger any more, only adding 1 helps.

* Time: **O(log target)** — a halving at least every second step.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/broken_calculator.hpp` | Solution |
| `tests/broken_calculator_test.cpp` | Tests |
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

* [v1-breadth-first-search](../v1-breadth-first-search/README.md): Breadth-first search (`O(target + startValue)` time, `O(target + startValue)` space)
