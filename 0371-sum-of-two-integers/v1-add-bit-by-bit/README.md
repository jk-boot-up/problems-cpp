# 371. Sum of Two Integers — v1: Add bit by bit

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Bit Manipulation &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/sum-of-two-integers/)

## Problem

Return `a + b` without using the `+` or `-` operators.

**Example**
```
1 + 2 = 3,   2 + 3 = 5,   -1 + 1 = 0
```

**Constraints**
* `-1000 <= a, b <= 1000`

## Approach: Add bit by bit

> A full adder handles the 32 places from the right.

**Like in hardware.** For two bits and the carry, the sum bit is their XOR. The new carry is 1 if at least two of the three are 1. The mask moves to the left by a shift. Negative numbers work by themselves because of the two's complement.

* Time: **O(1)** — always 32 steps.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/sum_of_two_integers.hpp` | Solution |
| `tests/sum_of_two_integers_test.cpp` | Tests |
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

* [v2-xor-and-carry](../v2-xor-and-carry/README.md): XOR and carry (`O(1)` time, `O(1)` space)
