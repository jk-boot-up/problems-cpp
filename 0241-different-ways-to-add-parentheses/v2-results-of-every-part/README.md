# 241. Different Ways to Add Parentheses — v2: Results of every part

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Divide & Conquer &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/different-ways-to-add-parentheses/)

## Problem

An expression consists of numbers and the operators `+`, `-`, `*`. Return the results of all possible ways to set parentheses, in any order.

**Example**
```
"2-1-1"   → [0,2]
"2*3-4*5" → [-34,-14,-10,-10,10]
```

**Constraints**
* up to `20` characters

## Approach: Results of every part

> Any operator can be the last one; combine all results of its left and right side.

**Interval DP.** Separate numbers and operators. `ways[i][j]` holds all results of the numbers `i … j`. For each operator between them as the last one, combine every left result with every right one. Short intervals come first, so each is computed only once.

* Time: **O(4^n / √n)** — `n` operators: the number of results is a Catalan number.
* Space: **O(4^n / √n)** — the stored results.

## Project layout

| Path | Contents |
|------|----------|
| `src/ways_to_compute.hpp` | Solution |
| `tests/ways_to_compute_test.cpp` | Tests |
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

* [v1-cut-the-text-at-every-operator](../v1-cut-the-text-at-every-operator/README.md): Cut the text at every operator (`O(4^n)` time, `O(4^n / √n)` space)
