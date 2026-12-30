# 1647. Minimum Deletions to Make Character Frequencies Unique — v1: Set of used frequencies

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-deletions-to-make-character-frequencies-unique/)

## Problem

Delete as few characters as possible so that no two different letters have the same frequency. Return the number of deletions.

**Example**
```
"aab"      → 0
"aaabbbcc" → 2
"ceabaacb" → 2
```

**Constraints**
* `1 <= s.length <= 10^5`, lowercase letters

## Approach: Set of used frequencies

> Lower each frequency until it is unused.

**No sorting.** Take the letters in any order. While the frequency is already taken, delete one more character. The order does not change the total number of deletions.

* Time: **O(n)** — at most `n` deletions in total.
* Space: **O(1)** — at most 26 values in the set.

Hash lookups use `MyHashMap` / `MyHashSet`, our own hash table (bucket array, chaining, resizing), instead of `std::unordered_map`.

## Project layout

| Path | Contents |
|------|----------|
| `src/unique_frequencies.hpp` | Solution |
| `src/my_hash_map.hpp` | Hash map written from scratch |
| `src/my_hash_set.hpp` | Hash set on top of it |
| `tests/unique_frequencies_test.cpp` | Tests |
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

* [v2-sorted-frequencies-with-a-limit](../v2-sorted-frequencies-with-a-limit/README.md): Sorted frequencies with a limit (`O(n)` time, `O(1)` space)
