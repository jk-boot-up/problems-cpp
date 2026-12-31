# 1290. Convert Binary Number in a Linked List to Integer — v1: Build a string and parse it

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Linked List &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/convert-binary-number-in-a-linked-list-to-integer/)

## Problem

A linked list of 0s and 1s is a binary number with the highest digit first. Return its decimal value.

**Example**
```
[1,0,1] → 5
[0]     → 0
```

**Constraints**
* at most 30 nodes

## Approach: Build a string and parse it

> Collect the digits and let the library convert them.

**Two steps.** Append each digit to a string, then parse it in base 2.

* Time: **O(n)** — collecting and parsing.
* Space: **O(n)** — the string.

Nodes are plain pointers, as on LeetCode, where nobody frees them. Here they are freed when the program ends.

## Project layout

| Path | Contents |
|------|----------|
| `src/binary_list_to_integer.hpp` | Solution |
| `src/list_node.hpp` | Linked list node |
| `tests/binary_list_to_integer_test.cpp` | Tests |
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

* [v2-shift-and-add](../v2-shift-and-add/README.md): Shift and add (`O(n)` time, `O(1)` space)
