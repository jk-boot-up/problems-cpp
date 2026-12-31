# 1823. Find the Winner of the Circular Game — v2: Josephus formula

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

## Approach: Josephus formula

> Work backwards from the last survivor: with each friend added, the winner's index shifts by k.

**Undo the renumbering.** With one friend, the winner has index 0. If the winner among `m - 1` friends has index `w`, then in the circle of `m` friends, where the count started `k` places earlier, the index is `(w + k) % m`. Build up from 1 to `n`.

* Time: **O(n)** — one step per friend.
* Space: **O(1)**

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

* [v1-simulate-with-a-queue](../v1-simulate-with-a-queue/README.md): Simulate with a queue (`O(n · k)` time, `O(n)` space)
