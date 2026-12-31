# 30. Substring with Concatenation of All Words — v1: Check every start

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Sliding Window &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/substring-with-concatenation-of-all-words/)

## Problem

You are given a string `s` and an array `words` of strings that all have the **same length**. A *concatenated substring* is a
substring of `s` made of every word in `words` exactly once, in any order. Return the starting indices of all concatenated
substrings in `s`, in any order.

**Example 1**
```
Input:  s = "barfoothefoobarman", words = ["foo","bar"]
Output: [0,9]
```

**Example 2**
```
Input:  s = "wordgoodgoodgoodbestword", words = ["word","good","best","word"]
Output: []
```

**Example 3**
```
Input:  s = "barfoofoobarthefoobarman", words = ["bar","foo","the"]
Output: [6,9,12]
```

**Constraints**
* `1 <= s.length <= 10^4`, `1 <= words.length <= 5000`, `1 <= words[i].length <= 30`

## Approach: Check every start

> For each start index, cut k words and compare their counts with the required counts.

**Brute force.** For each start `i` with room for `k` words, read the `k` consecutive chunks of length `L` and count them;
stop early when a chunk is not needed or is seen too often.

* Time: **O(n·k·L)** — n starts × k words × L characters to cut each word.
* Space: **O(k)** — the per-start count map.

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
| `src/substring_concatenation.hpp` | Solution |
| `src/my_hash_map.hpp` | Hash map written from scratch |
| `src/my_hash_set.hpp` | Hash set on top of it |
| `tests/substring_concatenation_test.cpp` | Tests |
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

* [v2-word-step-sliding-window](../v2-word-step-sliding-window/README.md): Word-step sliding window (`O(n·L)` time, `O(k)` space)
