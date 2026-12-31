# 1979. Find Greatest Common Divisor of Array — v1: Count down

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Number Theory &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-greatest-common-divisor-of-array/)

## Problem

Return the greatest common divisor of the smallest and the largest number of the array.

**Example**
```
[2,5,6,9,10] → 2
[7,5,6,8,3]  → 1
[3,3]        → 3
```

**Constraints**
* up to `1000` numbers up to `1000`

## Approach: Count down

> Test all possible divisors from the smallest number down.

**Brute force.** A common divisor cannot be larger than the smaller number. 1 always fits.

* Time: **O(n + V)** — up to `V` divisors, the smallest number.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/gcd_of_array.hpp` | Solution |
| `tests/gcd_of_array_test.cpp` | Tests |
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

* [v2-euclid-with-minimum-and-maximum](../v2-euclid-with-minimum-and-maximum/README.md): Euclid with minimum and maximum (`O(n + log V)` time, `O(1)` space)
