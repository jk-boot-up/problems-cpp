# 405. Convert a Number to Hexadecimal — v1: Divide by 16

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Bit Manipulation &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/convert-a-number-to-hexadecimal/)

## Problem

Return the 32-bit number `num` in hexadecimal notation with lowercase letters and without leading zeros. Negative numbers use two's complement. Library methods for this conversion are not allowed.

**Example**
```
26 → "1a"
-1 → "ffffffff"
```

**Constraints**
* `-2^31 <= num <= 2^31 - 1`

## Approach: Divide by 16

> Convert to an unsigned value first and collect the remainders.

**Arithmetic.** Two's complement means that a negative number stands for `num + 2^32`. With this positive `long long`, the usual conversion by division works.

* Time: **O(1)** — at most eight divisions.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/to_hex.hpp` | Solution |
| `tests/to_hex_test.cpp` | Tests |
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

* [v2-four-bits-per-digit](../v2-four-bits-per-digit/README.md): Four bits per digit (`O(1)` time, `O(1)` space)
