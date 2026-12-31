# 721. Accounts Merge — v1: DFS on the email graph

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Union Find &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/accounts-merge/)

## Problem

`accounts[i]` is a name followed by emails. Accounts that share an email belong to the same person (equal names alone prove nothing). Merge them and
return each person's name followed by their emails in sorted order.

**Example**
```
[[John, johnsmith@, john_newyork@], [John, johnsmith@, john00@], [Mary, mary@], [John, johnnybravo@]]
→ [[John, john00@, john_newyork@, johnsmith@], [Mary, mary@], [John, johnnybravo@]]
```

**Constraints**
* `1 <= accounts.length <= 1000`, `2 <= accounts[i].length <= 10`

## Approach: DFS on the email graph

> Connect the emails of an account to each other and collect each connected component with a depth-first search.

**Emails as nodes.** Link the first email of each account to all its others. Two accounts sharing an email then become one connected component. Walk each
unvisited component, sort its emails and put the name in front.

* Time: **O(E log E)** — building and walking is linear; sorting dominates.
* Space: **O(E)** — the adjacency lists.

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
| `src/accounts_merge.hpp` | Solution |
| `src/my_hash_map.hpp` | Hash map written from scratch |
| `src/my_hash_set.hpp` | Hash set on top of it |
| `tests/accounts_merge_test.cpp` | Tests |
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

* [v2-union-find-on-accounts](../v2-union-find-on-accounts/README.md): Union–find on accounts (`O(E log E)` time, `O(E)` space)
