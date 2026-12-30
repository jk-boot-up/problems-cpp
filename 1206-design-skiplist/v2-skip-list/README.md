# 1206. Design Skiplist — v2: Skip list

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Design &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/design-skiplist/)

## Problem

Design a skip list without built-in libraries: `search(target)`, `add(num)` (duplicates allowed) and `erase(num)` (removes one copy, false if there is none), each in O(log n) on average.

**Example**
```
add(1), add(2), add(3), search(0) → false
add(4), search(1) → true
erase(0) → false, erase(1) → true, search(1) → false
```

**Constraints**
* up to `5 * 10^4` calls, values up to `2 * 10^4`

## Approach: Skip list

> Stack sorted linked lists with fewer and fewer nodes, and move down a level whenever the next node is too large.

**Express lanes.** Every node gets a random height: 1, and one more with probability 1/2 each. Level 0 links all nodes, higher levels fewer. A search starts at the top and goes right while the next value is smaller, then down. The last node visited per level is where links must change for
adding and erasing.

* Time: **O(log n)** — on average, per call.
* Space: **O(n)** — two links per node on average.

Nodes are plain pointers, as on LeetCode. They are not freed, to keep the code about the algorithm.

## Project layout

| Path | Contents |
|------|----------|
| `src/skiplist.hpp` | Solution |
| `tests/skiplist_test.cpp` | Tests |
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

* [v1-sorted-linked-list](../v1-sorted-linked-list/README.md): Sorted linked list (`O(n)` time, `O(n)` space)
