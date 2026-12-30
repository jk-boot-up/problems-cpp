# 706. Design HashMap — v2: Separate chaining with resizing

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Design &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/design-hashmap/)

## Problem

Design a hash map **without** any built-in hash table library:
* `put(key, value)`: insert or update;
* `get(key)`: the value, or `-1` if the key is absent;
* `remove(key)`.

**Example**
```
put(1,1); put(2,2); get(1) → 1; get(3) → -1; put(2,1); get(2) → 1; remove(2); get(2) → -1
```

**Constraints**
* `0 <= key, value <= 10^6`; at most `10^4` calls.

## Approach: Separate chaining with resizing

> An array of buckets indexed by a hash of the key; colliding keys share a bucket's linked list; grow when it gets crowded.

**Buckets + chaining.** Keys are spread with `h ^ (h >> 16)` and masked to a power-of-two bucket count. Each bucket holds a singly linked
list of `(key, value)` nodes. When the number of entries exceeds 75% of the bucket count, double the array and re-insert every node, which
keeps chains short.

* Time: **O(1)** — average per operation.
* Space: **O(n)** — one node per key plus the bucket array.

Nodes are plain pointers, as on LeetCode. They are not freed, to keep the code about the algorithm.

## Project layout

| Path | Contents |
|------|----------|
| `src/design_hash_map.hpp` | Solution |
| `tests/design_hash_map_test.cpp` | Tests |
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

* [v1-array-with-all-keys](../v1-array-with-all-keys/README.md): Array with all keys (`O(1)` time, `O(R)` space)
