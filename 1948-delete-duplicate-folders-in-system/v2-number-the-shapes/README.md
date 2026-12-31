# 1948. Delete Duplicate Folders in System — v2: Number the shapes

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Trie &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/delete-duplicate-folders-in-system/)

## Problem

Each path is a list of folder names from the root. Two folders are identical if they contain the same non-empty set of identical subfolders (their own names do not matter). All identical folders are marked together with their subfolders and then deleted once. Return the remaining paths in any order.

**Example**
```
[[a],[c],[d],[a,b],[c,b],[d,a]] → [[d],[d,a]]
[[a,b],[c,d],[c],[a]]           → all four paths
```

**Constraints**
* up to `2 * 10^4` paths, each parent folder is also given

## Approach: Number the shapes

> Equal subtrees get the same number, so folders are compared by a single integer.

**Bottom up.** Build a tree of folders with sorted children. The shape of a folder is described by the names of its children together with their shape numbers. A map gives equal descriptions the same number. Empty folders have shape 0 and never count as duplicates. Afterwards, walk from the root and skip all folders whose shape occurs more than once.

* Time: **O(L log L)** — `L` is the total length of all paths; the children are kept sorted.
* Space: **O(L)** — tree and descriptions; numbers keep these short.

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
| `src/duplicate_folders.hpp` | Solution |
| `src/my_hash_map.hpp` | Hash map written from scratch |
| `src/my_hash_set.hpp` | Hash set on top of it |
| `src/string_utils.hpp` | Small string functions such as `split` and `join` |
| `tests/duplicate_folders_test.cpp` | Tests |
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

* [v1-write-out-whole-subtrees](../v1-write-out-whole-subtrees/README.md): Write out whole subtrees (`O(L²)` time, `O(L²)` space)
