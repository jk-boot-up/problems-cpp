# 66. Plus One — v1: Convert to a large integer

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/plus-one/)

## Problem

A large integer is given as an array of `digits` (most significant first, no leading zeros). Add one and return the resulting digits.

**Example**
```
[1,2,3] → [1,2,4],   [4,3,2,1] → [4,3,2,2],   [9] → [1,0]
```

**Constraints**
* `1 <= digits.length <= 100`; `0 <= digits[i] <= 9`

## Approach: Convert to a large integer

> Read the digits as a number, add 1, and split it again.

**Large number arithmetic.** The number can have 100 digits, so `long long` is not enough, and it is stored in groups of 32 bits. The conversion between text and number costs more than the addition itself.

* Time: **O(n²)** — conversion of a long number from and to decimal text.
* Space: **O(n)** — text and number.

## Project layout

| Path | Contents |
|------|----------|
| `src/plus_one.hpp` | Solution |
| `tests/plus_one_test.cpp` | Tests |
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

* [v2-carry-from-the-right](../v2-carry-from-the-right/README.md): Carry from the right (`O(n)` time, `O(1)` space)
