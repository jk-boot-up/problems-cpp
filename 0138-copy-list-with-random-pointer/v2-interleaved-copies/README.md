# 138. Copy List with Random Pointer — v2: Interleaved copies

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Linked List &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/copy-list-with-random-pointer/)

## Problem

Each node of a linked list has `val`, `next`, and `random`, which points to any node in the list or `null`. Return a **deep copy**:
new nodes with the same values whose `next` and `random` pointers mirror the original structure, never pointing into the original list.

**Example**
```
Input:  [[7,null],[13,0],[11,4],[10,2],[1,0]]   ([val, index of random])
Output: [[7,null],[13,0],[11,4],[10,2],[1,0]]   (a separate copy)
```

**Constraints**
* `0 <= n <= 1000`; `-10^4 <= Node.val <= 10^4`

## Approach: Interleaved copies

> Weave each copy right after its original, wire randoms via original.random.next, then unweave.

**Three passes, no map.** (1) Insert a copy after every node: `A → A' → B → B' …`. (2) For each original, set
`copy->random = original->random == nullptr ? nullptr : original->random->next`. (3) Split the woven list into the original and the copy.

* Time: **O(n)** — three linear passes.
* Space: **O(1)** — apart from the copied nodes themselves.

Nodes are plain pointers, as on LeetCode. They are not freed, to keep the code about the algorithm.

## Project layout

| Path | Contents |
|------|----------|
| `src/copy_random_list.hpp` | Solution |
| `tests/copy_random_list_test.cpp` | Tests |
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

* [v1-old-to-new-hash-map](../v1-old-to-new-hash-map/README.md): Old-to-new hash map (`O(n)` time, `O(n)` space)
