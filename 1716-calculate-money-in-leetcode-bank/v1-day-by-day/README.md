# 1716. Calculate Money in Leetcode Bank — v1: Day by day

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/calculate-money-in-leetcode-bank/)

## Problem

On the first Monday, 1 dollar is saved. Each day until Sunday, it is 1 dollar more than the day before; each Monday, 1 dollar more than the last Monday. Return the total after `n` days.

**Example**
```
n = 4  → 10   (1 + 2 + 3 + 4)
n = 10 → 37   (28 + 2 + 3 + 4)
n = 20 → 96
```

**Constraints**
* `1 <= n <= 1000`

## Approach: Day by day

> Add the amount of each day.

**Simulation.** Day `i` (counted from 0) brings `i / 7 + i % 7 + 1` dollars.

* Time: **O(n)** — one step per day.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/leetcode_bank.hpp` | Solution |
| `tests/leetcode_bank_test.cpp` | Tests |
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

* [v2-sums-of-weeks-and-days](../v2-sums-of-weeks-and-days/README.md): Sums of weeks and days (`O(1)` time, `O(1)` space)
