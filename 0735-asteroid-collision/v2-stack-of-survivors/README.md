# 735. Asteroid Collision — v2: Stack of survivors

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Stack &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/asteroid-collision/)

## Problem

Each asteroid's size is `|a|` and its direction is its sign (`+` right, `-` left); all move at the same speed. When two meet, the smaller
explodes; equal sizes both explode. Return the asteroids left after all collisions.

**Example**
```
[5,10,-5] → [5,10],   [8,-8] → [],   [10,2,-5] → [10],   [-2,-1,1,2] → [-2,-1,1,2]
```

**Constraints**
* `2 <= n <= 10^4`; `a != 0`

## Approach: Stack of survivors

> A stack of surviving asteroids; a left-moving one collides with right-moving ones on top until it dies or none remain.

**Stack.** Right-movers just push. A left-mover fights the right-movers on top of the stack: it destroys smaller ones, dies against larger
ones, and both vanish on a tie. If it survives, push it.

* Time: **O(n)** — each asteroid is pushed and popped at most once.
* Space: **O(n)** — the stack.

## Project layout

| Path | Contents |
|------|----------|
| `src/asteroid_collision.hpp` | Solution |
| `tests/asteroid_collision_test.cpp` | Tests |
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

* [v1-search-the-next-collision](../v1-search-the-next-collision/README.md): Search the next collision (`O(n²)` time, `O(n)` space)
