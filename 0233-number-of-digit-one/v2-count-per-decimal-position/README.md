# 233. Number of Digit One — v2: Count per decimal position

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/number-of-digit-one/)

## Problem

Return how often the digit 1 occurs in all numbers from 0 to `n`.

**Example**
```
13 → 6   (1, 10, 11 twice, 12, 13)
0  → 0
```

**Constraints**
* `0 <= n <= 10^9`

## Approach: Count per decimal position

> At each position, the digit 1 appears in regular blocks; only the last block may be incomplete.

**Split at each position.** For the place value `p`, let `high = n / (10p)`, `digit = n / p % 10` and `low = n % p`. There are `high` complete blocks with `p` ones each. In the last block: `p` more if the digit is above 1, `low + 1` if it is 1, none if it is 0.

* Time: **O(log n)** — one step per digit.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/number_of_digit_one.hpp` | Solution |
| `tests/number_of_digit_one_test.cpp` | Tests |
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

* [v1-look-at-every-number](../v1-look-at-every-number/README.md): Look at every number (`O(n log n)` time, `O(1)` space)
