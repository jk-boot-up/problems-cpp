# 1319. Number of Operations to Make Network Connected — v2: Count components

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Union Find &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/number-of-operations-to-make-network-connected/)

## Problem

`n` computers are linked by cables. You may unplug a cable and use it between any two computers. Return the minimum number of moves to connect all, or -1 if it is impossible.

**Example**
```
n = 4, [[0,1],[0,2],[1,2]]             → 1
n = 6, [[0,1],[0,2],[0,3],[1,2],[1,3]] → 2
n = 6, [[0,1],[0,2],[0,3],[1,2]]       → -1
```

**Constraints**
* `1 <= n <= 10^5`

## Approach: Count components

> With at least n − 1 cables, every move joins two separate parts.

**Enough cables is all that matters.** `n` computers need `n - 1` cables. If there are that many, every cable missing between components exists as a spare inside one. So the answer is the number of components minus 1. Union–find counts components: each successful union
reduces them by one.

* Time: **O(n + e · α(n))** — nearly linear.
* Space: **O(n)** — the parents.

## Project layout

| Path | Contents |
|------|----------|
| `src/connect_network.hpp` | Solution |
| `tests/connect_network_test.cpp` | Tests |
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

* [v1-count-components-with-dfs](../v1-count-components-with-dfs/README.md): Count components with DFS (`O(n + e)` time, `O(n + e)` space)
