# 739. Daily Temperatures — v2: Monotonic stack

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Stack &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/daily-temperatures/)

## Problem

For each day, return how many days you must wait for a **warmer** temperature (0 if none).

**Example**
```
[73,74,75,71,69,72,76,73] → [1,1,4,2,1,1,0,0]
```

**Constraints**
* `1 <= n <= 10^5`; `30 <= temperatures[i] <= 100`

## Approach: Monotonic stack

> A stack holds days still waiting for a warmer day; each new day resolves all colder days on the stack.

**Decreasing stack of indices.** For each day `i`, while today is warmer than the day on top of the stack, pop it and set
`answer[top] = i - top`. Then push `i`.

* Time: **O(n)** — each index is pushed and popped once.
* Space: **O(n)** — the stack.

## Project layout

| Path | Contents |
|------|----------|
| `src/daily_temperatures.hpp` | Solution |
| `tests/daily_temperatures_test.cpp` | Tests |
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

* [v1-look-ahead-from-each-day](../v1-look-ahead-from-each-day/README.md): Look ahead from each day (`O(n²)` time, `O(1)` space)
