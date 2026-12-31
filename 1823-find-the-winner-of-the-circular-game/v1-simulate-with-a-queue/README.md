# 1823. Find the Winner of the Circular Game — v1: Simulate with a queue

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Recursion &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-the-winner-of-the-circular-game/)

## Problem

Friends 1 to `n` sit in a circle. Starting at friend 1, count `k` friends clockwise including the start; the last one counted leaves. Continue from the next friend until one is left. Return the winner.

**Example**
```
n = 5, k = 2 → 3
n = 6, k = 5 → 1
```

**Constraints**
* `1 <= k <= n <= 500`

## Approach: Simulate with a queue

> Move k − 1 friends to the back of a queue, then remove the next one.

**Play the game.** The front of the queue is where counting starts. Friends who are counted but stay go to the back.

* Time: **O(n · k)** — `k` moves for each friend who leaves.
* Space: **O(n)** — the queue.

## Project layout

| Path | Contents |
|------|----------|
| `src/circular_game_winner.hpp` | Solution |
| `tests/circular_game_winner_test.cpp` | Tests |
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

* [v2-josephus-formula](../v2-josephus-formula/README.md): Josephus formula (`O(n)` time, `O(1)` space)
