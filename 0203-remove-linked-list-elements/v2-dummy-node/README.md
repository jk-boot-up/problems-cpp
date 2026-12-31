# 203. Remove Linked List Elements — v2: Dummy node

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Linked List &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/remove-linked-list-elements/)

## Problem

Remove all nodes with the value `val` from a linked list and return the new head.

**Example**
```
[1,2,6,3,4,5,6], val = 6 → [1,2,3,4,5]
[7,7,7,7], val = 7       → []
```

**Constraints**
* up to `10^4` nodes

## Approach: Dummy node

> A dummy node in front makes removing the head the same as removing any other node.

**Look one node ahead.** Stay on the last node that is kept. If the next node has the value, link past it and check again; otherwise move forward. The dummy node before the head means there is always such a node.

* Time: **O(n)** — every node once.
* Space: **O(1)**

Nodes are plain pointers, as on LeetCode, where nobody frees them. Here they are freed when the program ends.

## Project layout

| Path | Contents |
|------|----------|
| `src/remove_list_elements.hpp` | Solution |
| `src/list_node.hpp` | Linked list node |
| `tests/remove_list_elements_test.cpp` | Tests |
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

* [v1-recursion](../v1-recursion/README.md): Recursion (`O(n)` time, `O(n)` space)
