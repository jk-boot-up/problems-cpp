# 657. Robot Return to Origin — v1: Compare letter counts

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Simulation &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/robot-return-to-origin/)

## Problem

A robot starts at (0, 0) and moves by `U`, `D`, `L`, `R`. Return whether it ends at (0, 0).

**Example**
```
"UD" → true
"LL" → false
```

**Constraints**
* `1 <= moves.length <= 2 * 10^4`

## Approach: Compare letter counts

> There must be as many U as D and as many L as R.

**The order does not matter.** Count the four letters and compare the opposite ones.

* Time: **O(n)** — one pass.
* Space: **O(1)** — four counters.

## Project layout

| Path | Contents |
|------|----------|
| `src/robot_return_to_origin.hpp` | Solution |
| `tests/robot_return_to_origin_test.cpp` | Tests |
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

* [v2-follow-the-position](../v2-follow-the-position/README.md): Follow the position (`O(n)` time, `O(1)` space)
