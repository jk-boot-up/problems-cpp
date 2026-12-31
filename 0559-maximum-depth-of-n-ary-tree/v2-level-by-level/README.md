# 559. Maximum Depth of N-ary Tree — v2: Level by level

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Tree &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-depth-of-n-ary-tree/)

## Problem

Return the maximum depth (number of nodes on the longest root-to-leaf path) of an n-ary tree.

The tree uses `NaryMaxDepth.Node`, which has `val` and `children`.

**Example**
```
1 → (3 → 5, 6), 2, 4   → 3
```

**Constraints**
* `0 <= n <= 10^4`, height at most 1000

## Approach: Level by level

> Count how often the search goes one level down.

**Breadth-first search.** The queue contains exactly one level at the beginning of each round. This avoids deep recursion for long chains.

* Time: **O(n)** — every node enters the queue once.
* Space: **O(w)** — the widest level; up to `n`.

## Project layout

| Path | Contents |
|------|----------|
| `src/nary_max_depth.hpp` | Solution |
| `tests/nary_max_depth_test.cpp` | Tests |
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

* [v1-recursive-depth](../v1-recursive-depth/README.md): Recursive depth (`O(n)` time, `O(h)` space)
