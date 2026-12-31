# 19. Remove Nth Node From End of List — v2: One pass, gap of n

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Linked List &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/remove-nth-node-from-end-of-list/)

## Problem

Remove the `n`-th node from the **end** of the list and return its head.

**Example 1**
```
Input:  head = 1 → 2 → 3 → 4 → 5, n = 2
Output: 1 → 2 → 3 → 5
```

**Example 2**
```
Input:  head = 1, n = 1
Output: (empty)
```

**Constraints**
* `1 <= sz <= 30`; `1 <= n <= sz`

**Follow-up:** one pass.

## Approach: One pass, gap of n

> Send a lead pointer n steps ahead; when it falls off the end, the trailing pointer sits just before the target.

**Two pointers with a gap.** Start `fast` and `slow` at a dummy node. Move `fast` `n + 1` steps. Then move both until `fast` is
`nullptr`: `slow` is now just before the node to delete, so set `slow->next = slow->next->next`.

* Time: **O(L)** — one pass over the list.
* Space: **O(1)** — two pointers.

Nodes are plain pointers, as on LeetCode, where nobody frees them. Here they are freed when the program ends.

## Project layout

| Path | Contents |
|------|----------|
| `src/remove_nth_from_end.hpp` | Solution |
| `src/list_node.hpp` | Linked list node |
| `tests/remove_nth_from_end_test.cpp` | Tests |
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

* [v1-count-length-then-remove](../v1-count-length-then-remove/README.md): Count length, then remove (`O(L)` time, `O(1)` space)
