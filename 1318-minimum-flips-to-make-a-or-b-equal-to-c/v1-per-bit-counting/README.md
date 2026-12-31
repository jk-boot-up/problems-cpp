# 1318. Minimum Flips to Make a OR b Equal to c — v1: Per-bit counting

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Bit Manipulation &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-flips-to-make-a-or-b-equal-to-c/)

## Problem

Return the minimum number of single-bit flips in `a` and `b` so that `a | b == c`.

**Example**
```
a = 2, b = 6, c = 5 → 3,   a = 4, b = 2, c = 7 → 1,   a = 1, b = 2, c = 3 → 0
```

**Constraints**
* `1 <= a, b, c <= 10^9`

## Approach: Per-bit counting

> Bit by bit: if c's bit is 1, need one 1 among a and b; if it is 0, every 1 in a and b must be flipped.

**Independent bits.** For each of 31 bits: if `c`'s bit is 1 and both `a`, `b` bits are 0, one flip; if `c`'s bit is 0, flip every 1 bit in `a`
and `b` there.

* Time: **O(1)** — 31 bits.
* Space: **O(1)** — a counter.

## Project layout

| Path | Contents |
|------|----------|
| `src/minimum_flips.hpp` | Solution |
| `tests/minimum_flips_test.cpp` | Tests |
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

* [v2-handle-all-bits-at-once](../v2-handle-all-bits-at-once/README.md): Handle all bits at once (`O(1)` time, `O(1)` space)
