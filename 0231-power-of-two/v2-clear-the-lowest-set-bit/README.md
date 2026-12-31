# 231. Power of Two — v2: Clear the lowest set bit

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Bit Manipulation &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/power-of-two/)

## Problem

Return `true` if `n` is a power of two, that is `n == 2^x` for some integer `x >= 0`.

**Example**
```
1  → true   (2^0)
16 → true
3  → false
```

**Constraints**
* `-2^31 <= n <= 2^31 - 1`

## Approach: Clear the lowest set bit

> A power of two has exactly one 1-bit, and n & (n − 1) clears the lowest 1-bit.

**One bit.** Powers of two are positive and have a single 1-bit. Subtracting 1 turns that bit off and every bit below it on, so
`n & (n - 1)` is 0 exactly for powers of two (and for 0, which the `n > 0` check excludes).

* Time: **O(1)** — one bit operation.
* Space: **O(1)**.

## Project layout

| Path | Contents |
|------|----------|
| `src/power_of_two.hpp` | Solution |
| `tests/power_of_two_test.cpp` | Tests |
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

* [v1-halve-repeatedly](../v1-halve-repeatedly/README.md): Halve repeatedly (`O(log n)` time, `O(1)` space)
