# 652. Find Duplicate Subtrees — v2: Number each kind of subtree

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Tree &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-duplicate-subtrees/)

## Problem

Return one root for each kind of subtree that occurs at least twice (same structure and values).

**Example**
```
[1,2,3,4,null,2,4,null,null,4] → [[2,4],[4]]
[2,1,1]                        → [[1]]
[2,2,2,3,null,3,null]          → [[2,3],[3]]
```

**Constraints**
* up to `5000` nodes, `-200 <= val <= 200`

## Approach: Number each kind of subtree

> A subtree is described by its value and the numbers of its children, so keys stay short.

**Identifiers.** Process the children first. The triple of left number, value and right number describes the subtree completely; a new triple gets the next free number, 0 means no child. Count each number and report the subtree when the count becomes 2.

* Time: **O(n)** — one short key per node.
* Space: **O(n)** — map, counts and recursion.

Hash lookups use `MyHashMap` / `MyHashSet`, our own hash table (bucket array, chaining, resizing), instead of `std::unordered_map`.

Nodes are plain pointers, as on LeetCode. They are not freed, to keep the code about the algorithm.

## Project layout

| Path | Contents |
|------|----------|
| `src/duplicate_subtrees.hpp` | Solution |
| `src/my_hash_map.hpp` | Hash map written from scratch |
| `src/my_hash_set.hpp` | Hash set on top of it |
| `src/tree_node.hpp` | Binary tree node |
| `tests/duplicate_subtrees_test.cpp` | Tests |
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

* [v1-serialize-every-subtree](../v1-serialize-every-subtree/README.md): Serialize every subtree (`O(n²)` time, `O(n²)` space)
