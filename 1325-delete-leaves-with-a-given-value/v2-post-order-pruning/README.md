# 1325. Delete Leaves With a Given Value — v2: Post-order pruning

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Binary Tree DFS &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/delete-leaves-with-a-given-value/)

## Problem

Delete every leaf whose value is `target`. If deleting leaves turns a parent into a target-valued leaf, delete it too, and so on.

**Example**
```
[1,2,3,2,null,2,4], target = 2 → [1,null,3,null,4]
[1,3,3,3,2],        target = 3 → [1,3,null,null,2]
[1,2,null,2,null,2], target = 2 → [1]
```

**Constraints**
* `1 <= n <= 3000`

## Approach: Post-order pruning

> Clean the children first; a node that becomes a leaf with the target value is then removed too.

**Bottom-up.** Recurse into both children first and replace them with the pruned results. Only then check the node itself: if it has no
children left and its value is `target`, return `nullptr`.

* Time: **O(n)** — one call per node.
* Space: **O(h)** — recursion depth.

Nodes are plain pointers, as on LeetCode, where nobody frees them. Here they are freed when the program ends.

## Project layout

| Path | Contents |
|------|----------|
| `src/delete_leaves_with_value.hpp` | Solution |
| `src/tree_node.hpp` | Binary tree node |
| `tests/delete_leaves_with_value_test.cpp` | Tests |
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

* [v1-repeat-until-nothing-changes](../v1-repeat-until-nothing-changes/README.md): Repeat until nothing changes (`O(n · h)` time, `O(h)` space)
