# 473. Matchsticks to Square — v2: DP over used sticks

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Bit Manipulation &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/matchsticks-to-square/)

## Problem

All matchsticks must be used exactly once, without breaking, to form one square. Return whether this is possible.

**Example**
```
[1,1,2,2,2] → true
[3,3,3,3,4] → false
```

**Constraints**
* `1 <= n <= 15`, lengths up to `10^8`

## Approach: DP over used sticks

> Fill the sides one after another; the set of used sticks already determines how full the current side is.

**Bitmask DP.** The sum of the used sticks modulo the side length is the filled part of the current side. `filled[mask]` is this value, or -1 if the set cannot be placed without crossing a corner. From each reachable set, add every stick that still fits.

* Time: **O(n · 2^n)** — `n` sticks for each set.
* Space: **O(2^n)** — one value per set.

## Project layout

| Path | Contents |
|------|----------|
| `src/matchstick_square.hpp` | Solution |
| `tests/matchstick_square_test.cpp` | Tests |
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

* [v1-try-a-side-for-each-stick](../v1-try-a-side-for-each-stick/README.md): Try a side for each stick (`O(4^n)` time, `O(n)` space)
