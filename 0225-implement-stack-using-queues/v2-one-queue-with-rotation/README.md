# 225. Implement Stack using Queues — v2: One queue with rotation

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Design &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/implement-stack-using-queues/)

## Problem

Implement a LIFO stack (`push`, `pop`, `top`, `empty`) using only queue operations (add to back, remove/peek from front, size, isEmpty).

**Example**
```
push(1); push(2); top() → 2; pop() → 2; empty() → false
```

**Constraints**
* At most 100 calls; `pop`/`top` are only called on a non-empty stack.

## Approach: One queue with rotation

> After adding a new element to the queue, rotate the older ones behind it so the newest is always at the front.

**Rotate on push.** Add `x` at the back, then move the `size - 1` older elements from the front to the back. Now `x` is at the front, so
`pop` and `top` are plain queue operations.

* Time: **O(n)** — per push; pop/top are O(1).
* Space: **O(n)** — the queue.

## Project layout

| Path | Contents |
|------|----------|
| `src/my_stack.hpp` | Solution |
| `tests/my_stack_test.cpp` | Tests |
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

* [v1-two-queues](../v1-two-queues/README.md): Two queues (`O(n)` time, `O(n)` space)
