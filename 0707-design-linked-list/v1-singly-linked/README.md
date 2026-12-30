# 707. Design Linked List — v1: Singly linked

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Linked List &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/design-linked-list/)

## Problem

Implement a list without library classes: `get(index)` (or -1), `addAtHead`, `addAtTail`, `addAtIndex(index, val)` (insert before this index; at the end if `index` equals the length; ignore larger ones), `deleteAtIndex(index)`.

**Example**
```
addAtHead(1), addAtTail(3), addAtIndex(1, 2) → 1, 2, 3
get(1) → 2, deleteAtIndex(1), get(1) → 3
```

**Constraints**
* up to `2000` calls

## Approach: Singly linked

> One pointer per node and one sentinel in front of the head.

**Find the node before.** Inserting and deleting change the pointer of the previous node; the sentinel makes sure that there always is one. Appending needs a walk through the whole list.

* Time: **O(n)** — per access, also at the tail; O(1) at the head.
* Space: **O(n)** — the nodes, with one pointer each.

Nodes are plain pointers, as on LeetCode. They are not freed, to keep the code about the algorithm.

## Project layout

| Path | Contents |
|------|----------|
| `src/my_linked_list.hpp` | Solution |
| `tests/my_linked_list_test.cpp` | Tests |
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

* [v2-doubly-linked-with-sentinels](../v2-doubly-linked-with-sentinels/README.md): Doubly linked with sentinels (`O(n)` time, `O(n)` space)
