# 2502. Design Memory Allocator — v1: Array of owners

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Design &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/design-memory-allocator/)

## Problem

A memory array has `n` free units. `allocate(size, mID)` takes the leftmost run of `size` free units for `mID` and returns its start, or `-1`.
`freeMemory(mID)` frees all units owned by `mID` and returns how many there were.

**Example**
```
n = 10: allocate(1,1) → 0, allocate(1,2) → 1, allocate(1,3) → 2
freeMemory(2) → 1, allocate(3,4) → 3, allocate(1,1) → 1
allocate(1,1) → 6, freeMemory(1) → 3, allocate(10,2) → -1, freeMemory(7) → 0
```

**Constraints**
* `1 <= n, size, mID <= 1000`, up to `1000` calls

## Approach: Array of owners

> Store the owner of each unit; scan for a long enough run of zeros to allocate, and clear matching units to free.

**Simulate the memory.** `owner[i]` is the mID holding unit `i`, or 0. Allocation counts consecutive zeros and stops at the first run of length `size`.
Freeing scans the whole array.

* Time: **O(n)** — per call.
* Space: **O(n)** — the array.

## Project layout

| Path | Contents |
|------|----------|
| `src/memory_allocator.hpp` | Solution |
| `tests/memory_allocator_test.cpp` | Tests |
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

* [v2-sorted-map-of-free-blocks](../v2-sorted-map-of-free-blocks/README.md): Sorted map of free blocks (`O(b + log b)` time, `O(b)` space)
