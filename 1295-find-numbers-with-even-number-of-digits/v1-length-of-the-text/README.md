# 1295. Find Numbers with Even Number of Digits — v1: Length of the text

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-numbers-with-even-number-of-digits/)

## Problem

Return how many numbers in `nums` have an even number of digits.

**Example**
```
[12,345,2,6,7896] → 2,   [555,901,482,1771] → 1
```

**Constraints**
* `1 <= nums[i] <= 10^5`

## Approach: Length of the text

> Convert each number to text and look at the length.

**Shortest code.** The numbers are positive, so the length of the text is the number of digits.

* Time: **O(n · log M)** — one text with `log M` digits per number, `M` is the largest number; the chart shows the class for bounded numbers.
* Space: **O(log M)** — one text.

## Project layout

| Path | Contents |
|------|----------|
| `src/even_number_of_digits.hpp` | Solution |
| `tests/even_number_of_digits_test.cpp` | Tests |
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

* [v2-digit-counting](../v2-digit-counting/README.md): Digit counting (`O(n log M)` time, `O(1)` space)
