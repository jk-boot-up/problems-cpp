# 705. Design HashSet — v1: Unsorted list

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Design &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/design-hashset/)

## Problem

Design a hash set **without** any built-in hash table library: `add(key)`, `contains(key)`, `remove(key)` (removing a missing key does
nothing).

**Example**
```
add(1); add(2); contains(1) → true; contains(3) → false; add(2); contains(2) → true; remove(2); contains(2) → false
```

**Constraints**
* `0 <= key <= 10^6`; at most `10^4` calls.

## Approach: Unsorted list

> Keep all keys in one list and search it.

**Simplest structure.** Each operation goes through the list. The last key fills the gap of a removed one, so nothing has to move.

* Time: **O(n)** — for each operation.
* Space: **O(n)** — the keys.

## Project layout

| Path | Contents |
|------|----------|
| `src/design_hash_set.hpp` | Solution |
| `tests/design_hash_set_test.cpp` | Tests |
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

* [v2-separate-chaining-with-resizing](../v2-separate-chaining-with-resizing/README.md): Separate chaining with resizing (`O(1)` time, `O(n)` space)
* [v3-one-bit-per-possible-key](../v3-one-bit-per-possible-key/README.md): One bit per possible key (`O(1)` time, `O(R)` space)
