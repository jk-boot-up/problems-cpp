# 1319. Number of Operations to Make Network Connected — v1: Count components with DFS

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

## Approach: Count components with DFS

> Start a search at every computer not visited yet; each start is one component.

**Graph search.** Build neighbour lists, visit everything reachable from an unvisited computer, and count the starts.

* Time: **O(n + e)** — every computer and cable once.
* Space: **O(n + e)** — neighbour lists.

## Project layout

| Path | Contents |
|------|----------|
| `src/connect_network.hpp` | Solution |
| `src/container_utils.hpp` | `takeTop`, `takeFront`, `takeBack`: read and remove in one call |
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

* [v2-count-components](../v2-count-components/README.md): Count components (`O(n + e · α(n))` time, `O(n)` space)
