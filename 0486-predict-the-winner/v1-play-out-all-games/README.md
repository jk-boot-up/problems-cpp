# 486. Predict the Winner — v1: Play out all games

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Multidimensional DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/predict-the-winner/)

## Problem

Two players take turns taking a number from either end of `nums` and adding it to their score; both play as well as possible. Return whether player 1 wins or ties.

**Example**
```
[1,5,2]     → false
[1,5,233,7] → true
```

**Constraints**
* `1 <= nums.length <= 20`

## Approach: Play out all games

> Recursively try both ends for every turn.

**Minimax.** The same lead, computed without storing results; intervals are solved many times.

* Time: **O(2^n)** — two choices per turn.
* Space: **O(n)** — recursion depth.

## Project layout

| Path | Contents |
|------|----------|
| `src/predict_the_winner.hpp` | Solution |
| `tests/predict_the_winner_test.cpp` | Tests |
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

* [v2-best-score-difference](../v2-best-score-difference/README.md): Best score difference (`O(n²)` time, `O(n)` space)
