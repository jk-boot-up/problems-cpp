# 1550. Three Consecutive Odds — v1: Test each group of three

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Array &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/three-consecutive-odds/)

## Problem

Return whether the array contains three consecutive odd numbers.

**Example**
```
[2,6,4,1]                → false
[1,2,34,3,4,5,7,23,12]   → true   (5, 7, 23)
```

**Constraints**
* up to `1000` numbers

## Approach: Test each group of three

> Look at the last bit of three neighbours at once.

**Bitwise AND.** The product of three numbers is odd only if all are odd; the AND of their last bits says the same without large numbers.

* Time: **O(n)** — one test per start.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/three_odds.hpp` | Solution |
| `tests/three_odds_test.cpp` | Tests |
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

* [v2-count-the-current-run](../v2-count-the-current-run/README.md): Count the current run (`O(n)` time, `O(1)` space)
