# 2141. Maximum Running Time of N Computers — v1: Binary search on the time

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-running-time-of-n-computers/)

## Problem

`n` computers must run at the same time. Each needs one battery at any moment, and batteries can be swapped at whole minutes. `batteries[i]` lasts so many minutes in total. Return how many minutes all computers can run.

**Example**
```
n = 2, [3,3,3]   → 4
n = 2, [1,1,1,1] → 2
```

**Constraints**
* `1 <= n <= batteries.length <= 10^5`

## Approach: Binary search on the time

> A time t is possible if the batteries, each capped at t, provide n · t minutes.

**Check a time.** No battery can be used longer than `t` minutes in `t` minutes, since it serves only one computer at once. If the capped sum is at least `n · t`, there is always a schedule. Longer times are harder, so search for the largest possible one.

* Time: **O(n log V)** — `V` is the largest possible time.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/max_running_time.hpp` | Solution |
| `tests/max_running_time_test.cpp` | Tests |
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

* [v2-set-aside-batteries-that-are-too-large](../v2-set-aside-batteries-that-are-too-large/README.md): Set aside batteries that are too large (`O(n log n)` time, `O(1)` space)
