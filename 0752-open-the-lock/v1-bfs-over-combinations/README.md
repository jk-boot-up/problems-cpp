# 752. Open the Lock — v1: BFS over combinations

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Graph BFS &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/open-the-lock/)

## Problem

A lock has 4 wheels with digits 0–9; one move turns one wheel one step up or down (wrapping 9 ↔ 0). It starts at `"0000"`. Some
combinations are **deadends** that jam the lock. Return the fewest moves to reach `target`, or `-1`.

**Example**
```
deadends = ["0201","0101","0102","1212","2002"], target = "0202" → 6
deadends = ["8888"], target = "0009" → 1
```

**Constraints**
* `1 <= deadends.length <= 500`; all strings have 4 digits

## Approach: BFS over combinations

> Each of the 10,000 combinations is a node with 8 neighbours; BFS from 0000 avoiding dead ends.

**Shortest path.** BFS from `"0000"` level by level. From each combination generate the 8 one-move neighbours, skipping deadends and
anything already seen (both kept in a `MyHashSet`). The level at which `target` appears is the answer. If `"0000"` itself is a deadend,
nothing is reachable.

* Time: **O(10⁴ · 8 · 4)** — every combination at most once, 8 neighbours of 4 characters.
* Space: **O(10⁴)** — the visited set and queue.

Hash lookups use `MyHashMap` / `MyHashSet`, our own hash table (bucket array, chaining, resizing), instead of `std::unordered_map`.

**In an interview**, use the hash table of the standard library. The algorithm stays the same:

| Here | Standard library |
|------|------------------|
| `MyHashMap<K, V> map;` | `std::unordered_map<K, V> map;` |
| `MyHashSet<T> set;` | `std::unordered_set<T> set;` |
| `map[key]`, `map.at(key)`, `contains`, `erase`, `size`, `empty` | the same |
| `std::optional<V> v = map.get(key);` | `auto it = map.find(key);`, then `it != map.end()` and `it->second` |
| `V* v = map.find(key);` | the same `find`; it returns an iterator instead of a pointer |
| `map.getOrDefault(key, x)` | `auto it = map.find(key);`, then `it == map.end() ? x : it->second` |
| `map.putIfAbsent(key, value)` | `map.try_emplace(key, value).second` |
| `for (const auto& e : map)` with `e.key`, `e.value` | `for (const auto& [key, value] : map)` |

`std::unordered_map` has no ready-made hash for `std::vector` or `std::pair` keys; pass your own hash function, or use `std::map`.

## Project layout

| Path | Contents |
|------|----------|
| `src/open_the_lock.hpp` | Solution |
| `src/my_hash_map.hpp` | Hash map written from scratch |
| `src/my_hash_set.hpp` | Hash set on top of it |
| `tests/open_the_lock_test.cpp` | Tests |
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
  engine (use the 🔊 *Narration* button to turn the voice on or off; Amy reads unless you choose another voice from the list). Keys: space = play/pause, ← / → = step, 1–9 = scenario.
* **Complexity:** time and space cost, plotted against the common growth curves, and compared with the other approaches.

Switch between Light, Medium and Dark themes in the header.

## Other approaches

* [v2-search-from-both-ends](../v2-search-from-both-ends/README.md): Search from both ends (`O(10⁴ · 8 · 4)` time, `O(10⁴)` space)
