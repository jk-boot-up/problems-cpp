# 2954. Count the Number of Infection Sequences — v2: Mix the gaps, double the inner ones

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/count-the-number-of-infection-sequences/)

## Problem

`n` people stand in a line; those at the sorted positions `sick` are infected. In each step, one healthy person next to an infected one is infected. Return the number of different orders, modulo `10^9 + 7`.

**Example**
```
n = 5, sick = [0,4] → 4
n = 4, sick = [1]   → 3
```

**Constraints**
* `2 <= n <= 10^5`

## Approach: Mix the gaps, double the inner ones

> Interleave the gaps with a multinomial coefficient; an inner gap can be filled from both ends.

**Gaps are independent.** A gap at the border can be filled in only one order. A gap of length `g` between two infected people offers a choice of end each time except the last: `2^(g - 1)` orders. The steps of different gaps can be mixed freely: `healthy! / (g1! · g2! · …)`. Divide by using modular inverses of the factorials.

* Time: **O(n)** — factorials and one pass over the gaps.
* Space: **O(n)** — factorial tables.

## Project layout

| Path | Contents |
|------|----------|
| `src/infection_sequences.hpp` | Solution |
| `tests/infection_sequences_test.cpp` | Tests |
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

* [v1-binomials-with-pascal-s-triangle](../v1-binomials-with-pascal-s-triangle/README.md): Binomials with Pascal's triangle (`O(n²)` time, `O(n)` space)
