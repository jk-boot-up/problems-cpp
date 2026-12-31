# 2833. Furthest Point From Origin — v1: Walk twice

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Counting &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/furthest-point-from-origin/)

## Problem

Each move goes one step left (`L`) or right (`R`) on the number line, starting at 0. For a blank `_`, you choose the direction. Return the largest possible distance from 0 after all moves.

**Example**
```
"L_RL__R" → 3
"_R__LL_" → 5
"_______" → 7
```

**Constraints**
* up to `50` moves

## Approach: Walk twice

> Try all blanks to the right, then all blanks to the left.

**Two candidates.** The furthest point is the furthest one on the right or on the left. Mixing directions never helps.

* Time: **O(n)** — two passes.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/furthest_point.hpp` | Solution |
| `tests/furthest_point_test.cpp` | Tests |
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

* [v2-blanks-strengthen-the-larger-side](../v2-blanks-strengthen-the-larger-side/README.md): Blanks strengthen the larger side (`O(n)` time, `O(1)` space)
