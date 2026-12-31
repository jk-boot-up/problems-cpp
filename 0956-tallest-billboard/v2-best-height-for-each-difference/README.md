# 956. Tallest Billboard — v2: Best height for each difference

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Dynamic Programming &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/tallest-billboard/)

## Problem

Weld rods together to two supports of equal height; not all rods must be used. Return the largest possible height, or 0.

**Example**
```
[1,2,3,6]     → 6
[1,2,3,4,5,6] → 10
[1,2]         → 0
```

**Constraints**
* up to `20` rods with a total length of at most `5000`

## Approach: Best height for each difference

> Only the difference of both supports matters; for each one, keep the tallest lower support.

**DP over differences.** `low[d]` is the largest height of the lower support if the other one is higher by `d`. A new rod can be left out, put on the higher support (`d + rod`), or on the lower one: then the difference is `|d - rod|`, and the lower height grows by `min(d, rod)`. At the end, `low[0]` is the answer.

* Time: **O(n · S)** — `S` is the total length of all rods.
* Space: **O(S)** — two arrays.

## Project layout

| Path | Contents |
|------|----------|
| `src/tallest_billboard.hpp` | Solution |
| `tests/tallest_billboard_test.cpp` | Tests |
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

* [v1-three-choices-per-rod](../v1-three-choices-per-rod/README.md): Three choices per rod (`O(3^n)` time, `O(n)` space)
