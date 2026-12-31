# 365. Water and Jug Problem — v1: Search all states

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/water-and-jug-problem/)

## Problem

There are two jugs with `x` and `y` litres and unlimited water. You may fill a jug, empty it, or pour one into the other until it is full or the first is empty. Return whether both jugs together can hold exactly `target` litres.

**Example**
```
x = 3, y = 5, target = 4 → true
x = 2, y = 6, target = 5 → false
x = 1, y = 2, target = 3 → true
```

**Constraints**
* `1 <= x, y, target <= 10^3`

## Approach: Search all states

> Run a breadth-first search over the contents of both jugs.

**State graph.** A state is the pair of amounts. From each there are six moves: fill, empty or pour, for both jugs. Stop when the sum equals the target.

* Time: **O(x · y)** — each state is visited at most once.
* Space: **O(x · y)** — the visited states.

## Project layout

| Path | Contents |
|------|----------|
| `src/water_and_jug.hpp` | Solution |
| `tests/water_and_jug_test.cpp` | Tests |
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

* [v2-greatest-common-divisor](../v2-greatest-common-divisor/README.md): Greatest common divisor (`O(log(x + y))` time, `O(1)` space)
