# 754. Reach a Number — v1: Add moves one by one

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/reach-a-number/)

## Problem

You start at 0. Move number `i` goes `i` steps to the left or to the right. Return the fewest moves to land exactly on `target`.

**Example**
```
2 → 3   (1 − 2 + 3)
3 → 2   (1 + 2)
```

**Constraints**
* `-10^9 <= target <= 10^9`, `target != 0`

## Approach: Add moves one by one

> Increase the sum until it is large enough and has the right parity.

**Simple loop.** Same condition, without the formula. The number of moves grows only with the square root of the target.

* Time: **O(√t)** — `t` is the absolute target.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/reach_number.hpp` | Solution |
| `tests/reach_number_test.cpp` | Tests |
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

* [v2-parity-of-the-overshoot](../v2-parity-of-the-overshoot/README.md): Parity of the overshoot (`O(1)` time, `O(1)` space)
