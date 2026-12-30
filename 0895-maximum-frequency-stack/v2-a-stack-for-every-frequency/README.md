# 895. Maximum Frequency Stack — v2: A stack for every frequency

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Design &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-frequency-stack/)

## Problem

Design a stack with `push(val)` and `pop()`, which removes and returns the most frequent value; among equally frequent ones, the one closest to the top.

**Example**
```
push 5, 7, 5, 7, 4, 5; pop → 5, pop → 7, pop → 5, pop → 4
```

**Constraints**
* up to `2 * 10^4` calls; `pop` is never called on an empty stack

## Approach: A stack for every frequency

> The n-th copy of a value goes on stack n; pop from the highest stack that is not empty.

**Layers of copies.** Count each value. The first copy of a value goes on stack 1, the second on stack 2, and so on. Every value stays on all lower stacks too. The top of the highest stack is the most frequent and, among those, the latest value. When that stack becomes empty the
highest frequency drops by exactly one.

* Time: **O(1)** — per call.
* Space: **O(n)** — one entry per pushed value.

Hash lookups use `MyHashMap` / `MyHashSet`, our own hash table (bucket array, chaining, resizing), instead of `std::unordered_map`.

## Project layout

| Path | Contents |
|------|----------|
| `src/freq_stack.hpp` | Solution |
| `src/my_hash_map.hpp` | Hash map written from scratch |
| `src/my_hash_set.hpp` | Hash set on top of it |
| `tests/freq_stack_test.cpp` | Tests |
| `tests/my_hash_map_test.cpp` | Tests of the hash table |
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

* [v1-heap-of-frequency-time](../v1-heap-of-frequency-time/README.md): Heap of (frequency, time) (`O(log n)` time, `O(n)` space)
