# 2011. Final Value of Variable After Performing Operations — v2: Look at the middle character

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Simulation &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/final-value-of-variable-after-performing-operations/)

## Problem

The operations `++X` and `X++` increase X by 1, `--X` and `X--` decrease it by 1. X begins with 0. Return the final value.

**Example**
```
["--X","X++","X++"]       → 1
["X++","++X","--X","X--"] → 0
```

**Constraints**
* up to `100` operations

## Approach: Look at the middle character

> The character at index 1 is the sign in every operation.

**Common position.** In all four texts, the middle character is `+` or `-`. The ASCII codes are 43 and 45, so `44 - code` is directly +1 or -1.

* Time: **O(n)** — one character per operation.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/variable_operations.hpp` | Solution |
| `tests/variable_operations_test.cpp` | Tests |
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

* [v1-compare-the-texts](../v1-compare-the-texts/README.md): Compare the texts (`O(n)` time, `O(1)` space)
