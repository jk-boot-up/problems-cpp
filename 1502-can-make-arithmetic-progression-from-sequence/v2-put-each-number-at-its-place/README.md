# 1502. Can Make Arithmetic Progression From Sequence — v2: Put each number at its place

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Array &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/can-make-arithmetic-progression-from-sequence/)

## Problem

Return whether the numbers can be reordered so that all neighbours have the same difference.

**Example**
```
[3,5,1] → true
[1,2,4] → false
```

**Constraints**
* `2 <= arr.length <= 1000`

## Approach: Put each number at its place

> Minimum and maximum determine the step, and the step determines the index of every number.

**Cyclic placement.** The step is `(max - min) / (n - 1)` and must be a whole number. The number `x` belongs to index `(x - min) / step`; the division must work out without a remainder. Swap numbers to their places; if an equal number is already there, a duplicate has been found.

* Time: **O(n)** — each swap puts one number at its final place.
* Space: **O(1)** — in place.

## Project layout

| Path | Contents |
|------|----------|
| `src/arithmetic_progression.hpp` | Solution |
| `tests/arithmetic_progression_test.cpp` | Tests |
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

* [v1-sort-and-compare](../v1-sort-and-compare/README.md): Sort and compare (`O(n log n)` time, `O(n)` space)
