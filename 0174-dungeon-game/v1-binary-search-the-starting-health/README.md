# 174. Dungeon Game — v1: Binary search the starting health

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Multidimensional DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/dungeon-game/)

## Problem

A knight walks from the top-left to the bottom-right room, only right or down. Each room changes his health by `dungeon[r][c]`. His health must always stay at 1 or more. Return the smallest starting health that is enough.

**Example**
```
[[-2,-3,3],[-5,-10,1],[10,30,-5]] → 7
[[0]]                             → 1
```

**Constraints**
* `1 <= m, n <= 200`, `-1000 <= dungeon[r][c] <= 1000`

## Approach: Binary search the starting health

> Guess a starting health and check with a forward pass whether some path survives.

**Check a guess.** With a fixed start, the most health possible in each room can be computed forwards; a room is dead if that is below 1. More starting health never hurts, so binary search finds the smallest that works.

* Time: **O(m · n · log V)** — `V` is the largest possible need, about 400,000.
* Space: **O(n)** — one row per check.

## Project layout

| Path | Contents |
|------|----------|
| `src/dungeon_game.hpp` | Solution |
| `tests/dungeon_game_test.cpp` | Tests |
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

* [v2-dp-from-the-end](../v2-dp-from-the-end/README.md): DP from the end (`O(m · n)` time, `O(n)` space)
