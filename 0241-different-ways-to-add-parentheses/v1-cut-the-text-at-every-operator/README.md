# 241. Different Ways to Add Parentheses — v1: Cut the text at every operator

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

## Approach: Cut the text at every operator

> Solve the text on both sides of each operator recursively.

**Straight recursion.** A text without an operator is a number. The same parts are evaluated several times; storing them by text would avoid this.

* Time: **O(4^n)** — repeated parts included.
* Space: **O(4^n / √n)** — the results.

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

* [v2-results-of-every-part](../v2-results-of-every-part/README.md): Results of every part (`O(4^n / √n)` time, `O(4^n / √n)` space)
