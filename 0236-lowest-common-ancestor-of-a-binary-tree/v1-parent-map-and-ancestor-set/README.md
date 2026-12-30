# 236. Lowest Common Ancestor of a Binary Tree — v1: Parent map and ancestor set

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Binary Tree General &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-tree/)

## Problem

Given a binary tree and two of its nodes `p` and `q`, return their **lowest common ancestor**: the deepest node that has both `p`
and `q` as descendants (a node counts as a descendant of itself).

**Example 1**
```
Input:  root = [3,5,1,6,2,0,8,null,null,7,4], p = 5, q = 1
Output: 3
```

**Example 2**
```
Input:  same tree, p = 5, q = 4
Output: 5
```

**Constraints**
* `2 <= n <= 10^5`; values are unique; `p != q`; both exist in the tree.

## Approach: Parent map and ancestor set

> Record every node's parent, collect p's ancestors in a set, then climb from q until hitting one.

**Parent pointers.** Traverse once to fill a `MyHashMap<node, parent>`. Put all ancestors of `p` (including `p`) in a `MyHashSet`.
Climb from `q` until reaching a node in that set.

* Time: **O(n)** — one traversal plus two climbs.
* Space: **O(n)** — the parent map.

Hash lookups use `MyHashMap` / `MyHashSet`, our own hash table (bucket array, chaining, resizing), instead of `std::unordered_map`.

Nodes are plain pointers, as on LeetCode. They are not freed, to keep the code about the algorithm.

## Project layout

| Path | Contents |
|------|----------|
| `src/lowest_common_ancestor.hpp` | Solution |
| `src/my_hash_map.hpp` | Hash map written from scratch |
| `src/my_hash_set.hpp` | Hash set on top of it |
| `src/tree_node.hpp` | Binary tree node |
| `tests/lowest_common_ancestor_test.cpp` | Tests |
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

* [v2-recursive-search](../v2-recursive-search/README.md): Recursive search (`O(n)` time, `O(h)` space)
