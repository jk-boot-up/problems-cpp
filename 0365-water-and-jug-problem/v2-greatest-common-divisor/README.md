# 365. Water and Jug Problem — v2: Greatest common divisor

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/water-and-jug-problem/)

## Problem

There are two jugs with `x` and `y` litres and unlimited water. You may fill a jug, empty it, or pour one into the other until it is full or the first is empty. Return whether both jugs together can hold exactly `target` litres.

**Example**
```
x = 3, y = 5, target = 4 → true
x = 2, y = 6, target = 5 → false
x = 1, y = 2, target = 3 → true
```

**Constraints**
* `1 <= x, y, target <= 10^3`

## Approach: Greatest common divisor

> Exactly the multiples of gcd(x, y) up to x + y can be measured.

**Bézout's identity.** Every step changes the total amount by a whole jug, so it is always `a·x + b·y`, a multiple of the greatest common divisor. Conversely, each multiple up to `x + y` can be reached. Euclid's algorithm computes the divisor.

* Time: **O(log(x + y))** — Euclid's algorithm.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/water_and_jug.hpp` | Solution |
| `tests/water_and_jug_test.cpp` | Tests |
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

* [v1-search-all-states](../v1-search-all-states/README.md): Search all states (`O(x · y)` time, `O(x · y)` space)
