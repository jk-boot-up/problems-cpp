# 2360. Longest Cycle in a Graph — v2: Time stamps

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

## Approach: Time stamps

> Walk from every unvisited node; a node met again in the same walk closes a cycle.

**Stamp each node once.** A global clock gives every visited node a time. Note the time at which a walk starts. If the walk reaches a stamped node, it was either stamped in this walk (time at or after its start), so a cycle has the length `clock - time`, or in an earlier walk, so there is nothing new.

* Time: **O(n)** — each node is stamped once.
* Space: **O(n)** — the time stamps.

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

* [v1-peel-off-nodes-without-incoming-edges](../v1-peel-off-nodes-without-incoming-edges/README.md): Peel off nodes without incoming edges (`O(n)` time, `O(n)` space)
