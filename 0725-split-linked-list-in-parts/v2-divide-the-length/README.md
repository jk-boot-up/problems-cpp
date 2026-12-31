# 725. Split Linked List in Parts — v2: Divide the length

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Linked List &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/split-linked-list-in-parts/)

## Problem

Split a linked list into `k` consecutive parts whose lengths differ by at most one; earlier parts are never shorter than later ones. Parts can be empty (`null`).

**Example**
```
[1,2,3], k = 5                → [[1],[2],[3],[],[]]
[1,2,3,4,5,6,7,8,9,10], k = 3 → [[1,2,3,4],[5,6,7],[8,9,10]]
```

**Constraints**
* up to `1000` nodes, `1 <= k <= 50`

## Approach: Divide the length

> Length divided by k gives the size of all parts; the remainder gives one extra node to the first ones.

**Count, then cut.** First count the nodes. Every part has `n / k` nodes, the first `n % k` parts one more. Walk to the last node of each part and cut the link behind it.

* Time: **O(n + k)** — two passes over the list.
* Space: **O(1)** — besides the array of parts.

Nodes are plain pointers, as on LeetCode, where nobody frees them. Here they are freed when the program ends.

## Project layout

| Path | Contents |
|------|----------|
| `src/split_list_to_parts.hpp` | Solution |
| `src/list_node.hpp` | Linked list node |
| `tests/split_list_to_parts_test.cpp` | Tests |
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

* [v1-nodes-in-an-array](../v1-nodes-in-an-array/README.md): Nodes in an array (`O(n + k)` time, `O(n)` space)
