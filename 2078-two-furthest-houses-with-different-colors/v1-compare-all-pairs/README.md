# 2078. Two Furthest Houses With Different Colors — v1: Compare all pairs

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/two-furthest-houses-with-different-colors/)

## Problem

`colors[i]` is the color of house `i`. Return the greatest distance between two houses with different colors.

**Example**
```
[1,1,1,6,1,1,1] → 3
[1,8,3,8,3]     → 4
[0,1]           → 1
```

**Constraints**
* `2 <= n <= 100`; at least two colors occur

## Approach: Compare all pairs

> Test every pair of houses.

**Brute force.** At most 4950 pairs.

* Time: **O(n²)** — all pairs.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/furthest_houses.hpp` | Solution |
| `tests/furthest_houses_test.cpp` | Tests |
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

* [v2-one-of-the-ends-takes-part](../v2-one-of-the-ends-takes-part/README.md): One of the ends takes part (`O(n)` time, `O(1)` space)
