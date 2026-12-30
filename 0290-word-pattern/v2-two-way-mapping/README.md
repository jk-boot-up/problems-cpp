# 290. Word Pattern — v2: Two-way mapping

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Hashmap &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/word-pattern/)

## Problem

Given a `pattern` of letters and a string `s` of space-separated words, return `true` if `s` **follows** the pattern: there is a
one-to-one correspondence between pattern letters and words.

**Example 1**
```
Input:  pattern = "abba", s = "dog cat cat dog"
Output: true
```

**Example 2**
```
Input:  pattern = "abba", s = "dog cat cat fish"
Output: false
```

**Example 3**
```
Input:  pattern = "aaaa", s = "dog cat cat dog"
Output: false
```

**Constraints**
* `1 <= pattern.length <= 300`; `1 <= s.length <= 3000`; words are lowercase and separated by single spaces.

## Approach: Two-way mapping

> Each pattern letter must map to exactly one word and each word to exactly one letter.

**Bijection check.** Split `s` into words; if the counts differ, return `false`. Walk both together with two maps
(letter → word and word → letter); any conflict means the pattern is not followed.

* Time: **O(n)** — n is the length of s; each word is hashed once.
* Space: **O(n)** — the maps hold the distinct words.

Hash lookups use `MyHashMap` / `MyHashSet`, our own hash table (bucket array, chaining, resizing), instead of `std::unordered_map`.

## Project layout

| Path | Contents |
|------|----------|
| `src/word_pattern.hpp` | Solution |
| `src/my_hash_map.hpp` | Hash map written from scratch |
| `src/my_hash_set.hpp` | Hash set on top of it |
| `src/string_utils.hpp` | Small string functions such as `split` and `join` |
| `tests/word_pattern_test.cpp` | Tests |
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
  engine (use the 🔊 *Narration* button to turn the voice on or off; a female voice, Samantha when installed, is preferred). Keys: space = play/pause, ← / → = step, 1–9 = scenario.
* **Complexity:** time and space cost, plotted against the common growth curves, and compared with the other approaches.

Switch between Light, Medium and Dark themes in the header.

## Other approaches

* [v1-compare-first-positions](../v1-compare-first-positions/README.md): Compare first positions (`O(n²)` time, `O(n)` space)
