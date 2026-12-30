# 409. Longest Palindrome — v2: Set of open letters

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Hash Map &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/longest-palindrome/)

## Problem

Given a string of upper- and lower-case letters, return the length of the longest palindrome that can be **built** from those letters.
Letters are case-sensitive (`"Aa"` is not a palindrome).

**Example**
```
"abccccdd" → 7   ("dccaccd")
"a"        → 1
```

**Constraints**
* `1 <= s.length <= 2000`

## Approach: Set of open letters

> Every second occurrence completes a pair.

**Pairs directly.** A letter waits in the set until the same letter comes again; then both are used, one on each side. One letter that is still waiting can stand in the middle.

* Time: **O(n)** — one set access per letter.
* Space: **O(1)** — at most 52 different letters.

Hash lookups use `MyHashMap` / `MyHashSet`, our own hash table (bucket array, chaining, resizing), instead of `std::unordered_map`.

## Project layout

| Path | Contents |
|------|----------|
| `src/longest_palindrome.hpp` | Solution |
| `src/my_hash_map.hpp` | Hash map written from scratch |
| `src/my_hash_set.hpp` | Hash set on top of it |
| `tests/longest_palindrome_test.cpp` | Tests |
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

* [v1-count-letters](../v1-count-letters/README.md): Count letters (`O(n)` time, `O(1)` space)
