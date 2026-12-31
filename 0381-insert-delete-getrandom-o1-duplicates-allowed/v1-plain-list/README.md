# 381. Insert Delete GetRandom O(1) - Duplicates allowed — v1: Plain list

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Design &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/insert-delete-getrandom-o1-duplicates-allowed/)

## Problem

Design a collection that may hold duplicates, with average O(1) `insert(val)` (true if `val` was not present), `remove(val)` (removes one copy; true if it was present) and `getRandom()` (each element equally likely, so more copies mean a higher chance).

**Example**
```
insert(1) → true, insert(1) → false, insert(2) → true
getRandom() → 1 with probability 2/3, remove(1) → true, getRandom() → 1 or 2
```

**Constraints**
* up to `2 * 10^5` calls

## Approach: Plain list

> Append to a list and search it when removing.

**Linear search.** `insert` and `remove` search the list for the value. `getRandom` is already fast.

* Time: **O(n)** — per insert or remove; `getRandom` is O(1).
* Space: **O(n)** — the list.

## Project layout

| Path | Contents |
|------|----------|
| `src/randomized_collection.hpp` | Solution |
| `tests/randomized_collection_test.cpp` | Tests |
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

* [v2-list-plus-sets-of-positions](../v2-list-plus-sets-of-positions/README.md): List plus sets of positions (`O(1)` time, `O(n)` space)
