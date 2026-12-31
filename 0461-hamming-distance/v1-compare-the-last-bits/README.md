# 461. Hamming Distance — v1: Compare the last bits

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Bit Manipulation &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/hamming-distance/)

## Problem

Return the number of bit positions where `x` and `y` differ.

**Example**
```
x = 1, y = 4 → 2   (0001 vs 0100)
x = 3, y = 1 → 1
```

**Constraints**
* `0 <= x, y <= 2^31 - 1`

## Approach: Compare the last bits

> Compare one place after the other from the right.

**Bit by bit.** Divide both numbers by 2 until both are 0. The last bits differ if the remainders differ.

* Time: **O(1)** — at most 31 steps.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/hamming_distance.hpp` | Solution |
| `tests/hamming_distance_test.cpp` | Tests |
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

* [v2-xor-and-count-bits](../v2-xor-and-count-bits/README.md): XOR and count bits (`O(1)` time, `O(1)` space)
