# 2603. Collect Coins in a Tree — v2: Trim leaves twice

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Graph &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/collect-coins-in-a-tree/)

## Problem

In a tree, node `i` has a coin if `coins[i] == 1`. Starting at any node, you can collect all coins within distance 2 of where you stand, or move along an edge. Return the fewest edges you must walk
(repeats count) to collect every coin and return to the start.

**Example**
```
coins = [1,0,0,0,0,1], edges = 0-1-2-3-4-5                              → 2
coins = [0,0,0,1,1,0,0,1], edges = [[0,1],[0,2],[1,3],[1,4],[2,5],[5,6],[5,7]] → 2
```

**Constraints**
* `1 <= n <= 3 * 10^4`

## Approach: Trim leaves twice

> Cut away useless branches, then the outer two layers; every edge that is left is walked twice.

**Peel the tree.** Leaves without a coin never need a visit, so remove them again and again. Now every leaf has a coin, and it can be picked up from two steps away: remove two more layers of
leaves. What remains must be walked completely, there and back, so the answer is twice the number of remaining edges.

* Time: **O(n)** — each node and edge is removed once.
* Space: **O(n)** — adjacency and degrees.

## Project layout

| Path | Contents |
|------|----------|
| `src/collect_coins_in_tree.hpp` | Solution |
| `tests/collect_coins_in_tree_test.cpp` | Tests |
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

* [v1-try-every-start](../v1-try-every-start/README.md): Try every start (`O(n²)` time, `O(n)` space)
