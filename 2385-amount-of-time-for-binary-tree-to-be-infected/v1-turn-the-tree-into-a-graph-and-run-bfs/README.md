# 2385. Amount of Time for Binary Tree to Be Infected — v1: Turn the tree into a graph and run BFS

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Binary Tree DFS &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/amount-of-time-for-binary-tree-to-be-infected/)

## Problem

In a binary tree with unique values an infection starts at the node `start`. Every minute it spreads to all neighbours (children and parent). Return the minutes until the whole tree is infected.

**Example**
```
[1,5,3,null,4,10,6,9,2], start = 3 → 4
[1], start = 1                     → 0
```

**Constraints**
* up to `10^5` nodes

## Approach: Turn the tree into a graph and run BFS

> Add the link to the parent, then spread minute by minute.

**Simulate.** A first walk builds neighbour lists that include parents. BFS from the start then infects one layer per minute.

* Time: **O(n)** — two walks.
* Space: **O(n)** — neighbour lists and queue.

Hash lookups use `MyHashMap` / `MyHashSet`, our own hash table (bucket array, chaining, resizing), instead of `std::unordered_map`.

Nodes are plain pointers, as on LeetCode. They are not freed, to keep the code about the algorithm.

## Project layout

| Path | Contents |
|------|----------|
| `src/tree_infection_time.hpp` | Solution |
| `src/my_hash_map.hpp` | Hash map written from scratch |
| `src/my_hash_set.hpp` | Hash set on top of it |
| `src/tree_node.hpp` | Binary tree node |
| `tests/tree_infection_time_test.cpp` | Tests |
| `tests/my_hash_map_test.cpp` | Tests of the hash table |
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
  engine (use the 🔊 *Narration* button to turn the voice on or off; a female voice, Samantha when installed, is preferred). Keys: space = play/pause, ← / → = step, 1–9 = scenario.
* **Complexity:** time and space cost, plotted against the common growth curves, and compared with the other approaches.

Switch between Light, Medium and Dark themes in the header.

## Other approaches

* [v2-one-dfs-with-depth-and-distance](../v2-one-dfs-with-depth-and-distance/README.md): One DFS with depth and distance (`O(n)` time, `O(h)` space)
