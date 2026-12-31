# 2246. Longest Path With Different Adjacent Characters — v1: Depth-first search

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Tree &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/longest-path-with-different-adjacent-characters/)

## Problem

A tree with root 0 is given by `parent`; `s[i]` is the letter of node `i`. Return the number of nodes on the longest path on which neighbouring nodes have different letters.

**Example**
```
parent = [-1,0,0,1,1,2], s = "abacbe" → 3
parent = [-1,0,0,0], s = "aabc"       → 3
```

**Constraints**
* up to `10^5` nodes

## Approach: Depth-first search

> Each call returns the longest chain below and joins the two best ones.

**Recursion.** Collect the chains of all children with a different letter. The two longest ones form a path through this node.

* Time: **O(n)** — each node once.
* Space: **O(n)** — child lists and recursion depth (a chain of `10^5` nodes may need a larger stack).

## Project layout

| Path | Contents |
|------|----------|
| `src/longest_different_path.hpp` | Solution |
| `tests/longest_different_path_test.cpp` | Tests |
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

* [v2-peel-off-the-leaves](../v2-peel-off-the-leaves/README.md): Peel off the leaves (`O(n)` time, `O(n)` space)
