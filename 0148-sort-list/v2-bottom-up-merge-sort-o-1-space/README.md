# 148. Sort List — v2: Bottom-up merge sort (O(1) space)

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Divide & Conquer &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/sort-list/)

## Problem

Sort a linked list in ascending order and return its head.

**Example**
```
Input:  4 → 2 → 1 → 3
Output: 1 → 2 → 3 → 4
```

**Constraints**
* `0 <= n <= 5 * 10^4`; `-10^5 <= Node.val <= 10^5`

**Follow-up:** O(n log n) time and O(1) memory.

## Approach: Bottom-up merge sort (O(1) space)

> Merge sort without recursion: merge runs of size 1, 2, 4, … across the whole list.

**Bottom-up merge sort.** For `size = 1, 2, 4, …` while `size < length`: walk the list, cut off two runs of `size` nodes, merge them, and
attach the result to the tail of the rebuilt list. No recursion, so the extra memory is constant.

* Time: **O(n log n)** — log n rounds, each a linear pass.
* Space: **O(1)** — only a few pointers.

Nodes are plain pointers, as on LeetCode, where nobody frees them. Here they are freed when the program ends.

## Project layout

| Path | Contents |
|------|----------|
| `src/sort_list.hpp` | Solution |
| `src/list_node.hpp` | Linked list node |
| `src/string_utils.hpp` | Small string functions such as `split` and `join` |
| `tests/sort_list_test.cpp` | Tests |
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

* [v1-top-down-merge-sort](../v1-top-down-merge-sort/README.md): Top-down merge sort (`O(n log n)` time, `O(log n)` space)
