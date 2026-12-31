# 445. Add Two Numbers II — v1: Two stacks

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Linked List &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/add-two-numbers-ii/)

## Problem

Two non-empty linked lists hold non-negative integers with the **most significant digit first**. Return their sum as a list in the same
order, without reversing the input lists.

**Example**
```
[7,2,4,3] + [5,6,4] → [7,8,0,7]    (7243 + 564 = 7807)
[2,4,3]   + [5,6,4] → [8,0,7]
[0] + [0]           → [0]
```

**Constraints**
* `1 <= length <= 100`; no leading zeros except the number 0

## Approach: Two stacks

> Digits are stored most-significant first, so push them on stacks to add from the end.

**Stacks.** Push each list's digits onto a stack, so popping yields digits from least significant. Add with a carry, and **prepend** each
result digit as a new head node, which builds the answer in the right order.

* Time: **O(m + n)** — each digit is pushed and popped once.
* Space: **O(m + n)** — the stacks.

Nodes are plain pointers, as on LeetCode, where nobody frees them. Here they are freed when the program ends.

## Project layout

| Path | Contents |
|------|----------|
| `src/add_two_numbers_ii.hpp` | Solution |
| `src/container_utils.hpp` | `takeTop`, `takeFront`, `takeBack`: read and remove in one call |
| `src/list_node.hpp` | Linked list node |
| `tests/add_two_numbers_ii_test.cpp` | Tests |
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

* [v2-reverse-the-lists](../v2-reverse-the-lists/README.md): Reverse the lists (`O(m + n)` time, `O(1)` space)
