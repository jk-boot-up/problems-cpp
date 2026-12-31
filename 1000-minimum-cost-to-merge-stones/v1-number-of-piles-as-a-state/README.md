# 1000. Minimum Cost to Merge Stones — v1: Number of piles as a state

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Multidimensional DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-cost-to-merge-stones/)

## Problem

One move merges exactly `k` neighbouring piles into one and costs the number of stones in them. Return the lowest total cost to get a single pile, or `-1`.

**Example**
```
[3,2,4,1], k = 2   → 20
[3,2,4,1], k = 3   → -1
[3,5,1,2,6], k = 3 → 25
```

**Constraints**
* up to `30` piles, `2 <= k <= 30`

## Approach: Number of piles as a state

> Ask for the cost to turn an interval into exactly m piles.

**Recursion with memory.** One pile: first make `k` piles, then merge them. Several piles: the left part becomes one pile, the rest `m - 1` piles. This follows the rules directly, with one dimension more.

* Time: **O(n³)** — `n² · k` states with `n / k` split positions.
* Space: **O(n² · k)** — the memory.

## Project layout

| Path | Contents |
|------|----------|
| `src/merge_stones.hpp` | Solution |
| `tests/merge_stones_test.cpp` | Tests |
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

* [v2-merge-as-far-as-possible](../v2-merge-as-far-as-possible/README.md): Merge as far as possible (`O(n³ / k)` time, `O(n²)` space)
