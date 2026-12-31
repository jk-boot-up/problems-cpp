# 2974. Minimum Number Game — v1: Search the smallest number each time

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Sorting &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-number-game/)

## Problem

In every round, Alice removes the smallest number, then Bob removes the next smallest one. After that, Bob appends his number to `arr` first, then Alice appends hers. This goes on until `nums` is empty. Return `arr`.

**Example**
```
[5,4,2,3] → [3,2,5,4]
[2,5]     → [5,2]
```

**Constraints**
* `2 <= n <= 100`, `n` even

## Approach: Search the smallest number each time

> Play the game as described.

**Simulation.** Every move looks through all numbers that are still there. A used number is marked with the largest `int`.

* Time: **O(n²)** — one search per move.
* Space: **O(n)** — copy and result.

## Project layout

| Path | Contents |
|------|----------|
| `src/number_game.hpp` | Solution |
| `tests/number_game_test.cpp` | Tests |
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

* [v2-sort-and-swap-pairs](../v2-sort-and-swap-pairs/README.md): Sort and swap pairs (`O(n log n)` time, `O(n)` space)
