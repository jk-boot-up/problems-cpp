# 146. LRU Cache — v2: Hash map + doubly linked list

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Linked List &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/lru-cache/)

## Problem

Design a **Least Recently Used** cache with a fixed `capacity`:
* `int get(int key)`: return the value if the key exists, otherwise `-1`. A successful get marks the key as most recently used.
* `void put(int key, int value)`: insert or update the key. If this exceeds the capacity, evict the **least recently used** key.

Both operations must run in **O(1)** average time.

**Example**
```
LRUCache(2); put(1,1); put(2,2); get(1) → 1; put(3,3) evicts 2; get(2) → -1;
put(4,4) evicts 1; get(1) → -1; get(3) → 3; get(4) → 4
```

**Constraints**
* `1 <= capacity <= 3000`; at most `2 * 10^5` calls.

## Approach: Hash map + doubly linked list

> A hash map finds nodes in O(1); a doubly linked list keeps them in recency order so the oldest is at the tail.

**`MyHashMap<key, node>` + doubly linked list.** The list runs from most recent (after `head`) to least recent (before `tail`), with two
sentinel nodes so there are no null checks. `get` moves the node to the front. `put` updates or inserts at the front; if the size
exceeds capacity, remove the node before `tail` and delete its key from the map. The map stores pointers to the list nodes.

* Time: **O(1)** — average per operation: hash lookups plus constant pointer changes.
* Space: **O(capacity)** — one node and one map entry per cached key.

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
| `src/lru_cache.hpp` | Solution |
| `src/my_hash_map.hpp` | Hash map written from scratch |
| `src/my_hash_set.hpp` | Hash set on top of it |
| `tests/lru_cache_test.cpp` | Tests |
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

* [v1-list-in-order-of-use](../v1-list-in-order-of-use/README.md): List in order of use (`O(capacity)` time, `O(capacity)` space)
