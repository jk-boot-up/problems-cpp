# 30. Substring with Concatenation of All Words — v2: Word-step sliding window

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

## Approach: Word-step sliding window

> All words share one length L, so slide a word-sized window for each of the L starting offsets, counting words in the window.

**Sliding window in word-sized steps.** Let `L` be the word length and `k` the number of words. For each offset `0..L-1`, slide
a window over `s` one word at a time, keeping a count of the words inside. If a word is not in `words`, reset the window. If a word
appears too often, drop words from the left until it doesn't. When the window holds `k` words, record its start.

* Time: **O(n·L)** — L offsets, each scanning about n / L words, and each word costs O(L) to cut out and hash.
* Space: **O(k)** — the two word-count maps.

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

* [v1-check-every-start](../v1-check-every-start/README.md): Check every start (`O(n·k·L)` time, `O(k)` space)
