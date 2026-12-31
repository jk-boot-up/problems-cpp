# 190. Reverse Bits — v2: Bit-by-bit shifting

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Bit Manipulation &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/reverse-bits/)

## Problem

Reverse the bits of a 32-bit **unsigned** integer (it arrives in an `int`, so the top bit may be the sign bit).

**Example**
```
Input:  00000010100101000001111010011100   (43261596)
Output: 00111001011110000010100101000000   (964176192)
```

**Constraints**
* The input is a 32-bit binary value.

**Follow-up:** if called many times, how would you optimize it?

## Approach: Bit-by-bit shifting

> Shift bits out of n from the right and into the result from the left, 32 times.

**Shift and build.** 32 times: shift `result` left, add `n & 1`, then shift `n` right as an `unsigned` value, so that zeros come in from the left.

* Time: **O(1)** — always 32 iterations.
* Space: **O(1)** — one int.

## Project layout

| Path | Contents |
|------|----------|
| `src/reverse_bits.hpp` | Solution |
| `tests/reverse_bits_test.cpp` | Tests |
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

* [v1-swap-halves-divide-and-conquer](../v1-swap-halves-divide-and-conquer/README.md): Swap halves (divide and conquer) (`O(1)` time, `O(1)` space)
