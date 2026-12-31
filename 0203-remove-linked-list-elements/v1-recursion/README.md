# 203. Remove Linked List Elements — v1: Recursion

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

## Approach: Recursion

> Clean the rest first, then decide about the head.

**One node per call.** The result for the list is the cleaned rest, with the head in front unless it has the value.

* Time: **O(n)** — one call per node.
* Space: **O(n)** — recursion depth.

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

* [v2-dummy-node](../v2-dummy-node/README.md): Dummy node (`O(n)` time, `O(1)` space)
