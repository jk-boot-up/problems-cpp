# 909. Snakes and Ladders — v2: BFS over squares

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Graph BFS &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/snakes-and-ladders/)

## Problem

An `n × n` board is numbered `1..n²` in a **boustrophedon** pattern starting at the bottom-left (row direction alternates). From
square `cur`, a die roll moves you to any of `cur+1 .. min(cur+6, n²)`. If that square has `board[r][c] != -1`, you must take the
snake or ladder to that square (only one per move). Return the fewest rolls to reach `n²`, or `-1`.

**Example**
```
Input:  board = [[-1,-1,-1,-1,-1,-1],[-1,-1,-1,-1,-1,-1],[-1,-1,-1,-1,-1,-1],
                 [-1,35,-1,-1,13,-1],[-1,-1,-1,-1,-1,-1],[-1,15,-1,-1,-1,-1]]
Output: 4
```

**Constraints**
* `2 <= n <= 20`; squares 1 and n² have no snake or ladder.

## Approach: BFS over squares

> Each square is a node with edges to the next six squares (after following a snake or ladder); BFS finds the fewest rolls.

**BFS.** Convert a square number to `(row, col)`: `row = n - 1 - (s - 1) / n`, `col = (s - 1) % n`, mirrored on every other row.
BFS from square 1; neighbours are the next six squares after following any snake or ladder. The first time `n²` is dequeued gives the
minimum number of rolls.

* Time: **O(n²)** — each square is visited once with six edges.
* Space: **O(n²)** — the distance array.

## Project layout

| Path | Contents |
|------|----------|
| `src/snakes_and_ladders.hpp` | Solution |
| `tests/snakes_and_ladders_test.cpp` | Tests |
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

* [v1-update-until-nothing-changes](../v1-update-until-nothing-changes/README.md): Update until nothing changes (`O(n² · r)` time, `O(n²)` space)
