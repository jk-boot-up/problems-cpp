# 622. Design Circular Queue — v1: Linked nodes

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Design &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/design-circular-queue/)

## Problem

Implement a fixed-capacity circular queue:

* `MyCircularQueue(int k)`
* `bool enQueue(int value)`, `bool deQueue()` — return `false` when full / empty.
* `int Front()`, `int Rear()` — return `-1` when empty.
* `bool isEmpty()`, `bool isFull()`

**Example**
```
k = 3: enQueue(1) true, enQueue(2) true, enQueue(3) true, enQueue(4) false,
Rear() 3, isFull() true, deQueue() true, enQueue(4) true, Rear() 4
```

**Constraints**
* `1 <= k <= 1000`, up to 3000 calls

## Approach: Linked nodes

> Append at the tail, remove at the head, and count the nodes.

**No fixed array.** Each value gets its own node. The queue is full when the counter reaches `k`. This needs memory only for existing values, but one object for each of them.

* Time: **O(1)** — for every method.
* Space: **O(k)** — one node per value.

Nodes are plain pointers, as on LeetCode. They are not freed, to keep the code about the algorithm.

## Project layout

| Path | Contents |
|------|----------|
| `src/my_circular_queue.hpp` | Solution |
| `tests/my_circular_queue_test.cpp` | Tests |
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

* [v2-array-with-head-and-size](../v2-array-with-head-and-size/README.md): Array with head and size (`O(1)` time, `O(k)` space)
