# 2360. Longest Cycle in a Graph — v1: Peel off nodes without incoming edges

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Graph General &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/longest-cycle-in-a-graph/)

## Problem

In a directed graph each node has at most one outgoing edge: to `edges[i]`, or none if it is -1. Return the length of the longest cycle, or -1 if there is none.

**Example**
```
[3,3,4,2,3] → 3
[2,-1,3,1]  → -1
```

**Constraints**
* `2 <= n <= 10^5`, `edges[i] != i`

## Approach: Peel off nodes without incoming edges

> Remove everything outside cycles first; what remains consists of cycles only.

**Topological removal.** Nodes with no incoming edge cannot be on a cycle. Remove them, which may free others. Every remaining node has exactly one incoming and one outgoing edge, so the rest falls into separate cycles that are easy to count.

* Time: **O(n)** — each node is removed or counted once.
* Space: **O(n)** — in-degrees and marks.

## Project layout

| Path | Contents |
|------|----------|
| `src/longest_cycle.hpp` | Solution |
| `tests/longest_cycle_test.cpp` | Tests |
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

* [v2-time-stamps](../v2-time-stamps/README.md): Time stamps (`O(n)` time, `O(n)` space)
