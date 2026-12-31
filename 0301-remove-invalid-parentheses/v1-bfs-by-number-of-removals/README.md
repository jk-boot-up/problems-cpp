# 301. Remove Invalid Parentheses — v1: BFS by number of removals

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Backtracking &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/remove-invalid-parentheses/)

## Problem

Remove the **minimum** number of parentheses to make the string valid. Return every distinct valid result, in any order. Letters stay.

**Example**
```
"()())()"  → ["(())()","()()()"]
"(a)())()" → ["(a())()","(a)()()"]
")("       → [""]
```

**Constraints**
* `1 <= s.length <= 25`; `s` has letters and parentheses, at most 20 parentheses

## Approach: BFS by number of removals

> Level k of a BFS holds every string with k characters removed; the first level with a valid string is the answer.

**Breadth-first.** Start from `s`. Check every string on the current level; if any are valid, return those. Otherwise build the next level
by deleting one parenthesis from each string, using a `MyHashSet` so each string is generated once.

* Time: **O(2ⁿ · n)** — in the worst case many subsets are explored, each checked in linear time.
* Space: **O(2ⁿ · n)** — the levels and the visited set.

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
| `src/remove_invalid_parentheses.hpp` | Solution |
| `src/my_hash_map.hpp` | Hash map written from scratch |
| `src/my_hash_set.hpp` | Hash set on top of it |
| `tests/remove_invalid_parentheses_test.cpp` | Tests |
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

* [v2-dfs-with-counted-removals](../v2-dfs-with-counted-removals/README.md): DFS with counted removals (`O(2ⁿ · n)` time, `O(n²)` space)
