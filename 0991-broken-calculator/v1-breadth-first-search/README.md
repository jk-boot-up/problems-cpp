# 991. Broken Calculator — v1: Breadth-first search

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

## Approach: Breadth-first search

> Explore all numbers reachable with one, two, three … operations.

**Forward search.** Each number leads to its double and to itself minus 1. Numbers above twice the target (or the start) are never useful, since only subtraction would bring them back.

* Time: **O(target + startValue)** — each number is visited once.
* Space: **O(target + startValue)** — visited marks and queue.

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

* [v2-work-backwards-from-the-target](../v2-work-backwards-from-the-target/README.md): Work backwards from the target (`O(log target)` time, `O(1)` space)
