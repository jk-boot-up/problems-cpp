# 2429. Minimize XOR — v2: Correct the number of ones

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Bit Manipulation &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimize-xor/)

## Problem

Find the number `x` that has as many 1 bits as `num2` and for which `x XOR num1` is smallest.

**Example**
```
num1 = 3, num2 = 5  → 3
num1 = 1, num2 = 12 → 3
```

**Constraints**
* `1 <= num1, num2 <= 10^9`

## Approach: Correct the number of ones

> Start with num1 and add or remove ones at the lowest places.

**Cheap places first.** `x = num1` would give 0. If it has too many ones, some must be removed: the lowest ones cost least. If it has too few, set the lowest zeros. `x & (x - 1)` removes the lowest one, `x | (x + 1)` sets the lowest zero.

* Time: **O(log n)** — one step per changed bit.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/minimize_xor.hpp` | Solution |
| `tests/minimize_xor_test.cpp` | Tests |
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

* [v1-build-from-the-top](../v1-build-from-the-top/README.md): Build from the top (`O(log n)` time, `O(1)` space)
