# 319. Bulb Switcher — v1: Count the squares one by one

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/bulb-switcher/)

## Problem

There are `n` bulbs, all off. In round `i` (for `i = 1..n`) you toggle every `i`-th bulb. Return how many bulbs are on after `n` rounds.

**Example**
```
n = 3 → 1
n = 0 → 0
n = 1 → 1
```

**Constraints**
* `0 <= n <= 10^9`

## Approach: Count the squares one by one

> A bulb stays on only if its number is a square, so go from square to square.

**Why squares?** Bulb `b` is toggled once for each divisor of `b`. Divisors come in pairs such as 2 · 6 = 12, so their number is even, except for squares, where one divisor is paired with itself. Simulating all rounds would take O(n log n) steps, which is too slow for `n` up to 10⁹. The next square after `r²` is `2r + 1` further.

* Time: **O(√n)** — one step per square; the chart shows the next larger class.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/bulb_switcher.hpp` | Solution |
| `tests/bulb_switcher_test.cpp` | Tests |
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

* [v2-count-perfect-squares](../v2-count-perfect-squares/README.md): Count perfect squares (`O(1)` time, `O(1)` space)
