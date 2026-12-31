# 2520. Count the Digits That Divide a Number — v2: Split off the digits

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/count-the-digits-that-divide-a-number/)

## Problem

Return how many digits of `num` divide `num`; repeated digits count each time. `num` contains no 0.

**Example**
```
7    → 1
121  → 2
1248 → 4
```

**Constraints**
* `1 <= num <= 10^9`

## Approach: Split off the digits

> Take the last digit with modulo 10 until nothing is left.

**Modulo and division.** `rest % 10` is the last digit, `rest / 10` removes it. Test each digit against the original number.

* Time: **O(log num)** — one step per digit.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/digits_that_divide.hpp` | Solution |
| `tests/digits_that_divide_test.cpp` | Tests |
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

* [v1-count-each-digit-once](../v1-count-each-digit-once/README.md): Count each digit once (`O(log num)` time, `O(1)` space)
