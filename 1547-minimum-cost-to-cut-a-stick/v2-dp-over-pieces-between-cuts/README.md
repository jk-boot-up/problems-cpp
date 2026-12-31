# 1547. Minimum Cost to Cut a Stick — v2: DP over pieces between cuts

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Multidimensional DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-cost-to-cut-a-stick/)

## Problem

A stick of length `n` must be cut at all positions in `cuts`, in any order. A cut costs the current length of the piece. Return the lowest total cost.

**Example**
```
n = 7, cuts = [1,3,4,5]   → 16
n = 9, cuts = [5,6,1,4,2] → 22
```

**Constraints**
* `1 <= cuts.length <= 100`

## Approach: DP over pieces between cuts

> Choose the first cut of each piece; it costs the length of the piece and leaves two independent ones.

**Interval DP.** Sort the cuts and add the ends 0 and `n`. `cost[i][j]` is the cost to make all cuts strictly between the borders `i` and `j`: the length plus the minimum over the first cut `k` of `cost[i][k] + cost[k][j]`. Compute short intervals first.

* Time: **O(c³)** — `c` cuts: all intervals with all first cuts.
* Space: **O(c²)** — the table.

## Project layout

| Path | Contents |
|------|----------|
| `src/min_cost_to_cut_stick.hpp` | Solution |
| `tests/min_cost_to_cut_stick_test.cpp` | Tests |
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

* [v1-try-every-order](../v1-try-every-order/README.md): Try every order (`O(3^c)` time, `O(c)` space)
