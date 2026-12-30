# 1044. Longest Duplicate Substring — v2: Binary search with a rolling hash

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** String Matching &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/longest-duplicate-substring/)

## Problem

Return the longest substring that occurs at least twice in `s` (the occurrences may overlap), or `""`.

**Example**
```
"banana" → "ana"
"abcd"   → ""
```

**Constraints**
* `2 <= s.length <= 3 * 10^4`

## Approach: Binary search with a rolling hash

> If a length occurs twice, all shorter ones do too; test each length with a rolling hash.

**Search the length.** For a length, slide a window over `s` and update a hash value: remove the first letter, append the next. Equal hashes may be a chance hit, so compare the texts with all earlier starts of this hash. A 61-bit prime makes chance hits practically impossible.

* Time: **O(n log n)** — on average; one linear pass per tested length, with one text comparison for the hit.
* Space: **O(n)** — the hash values of a pass.

Hash lookups use `MyHashMap` / `MyHashSet`, our own hash table (bucket array, chaining, resizing), instead of `std::unordered_map`.

## Project layout

| Path | Contents |
|------|----------|
| `src/longest_duplicate_substring.hpp` | Solution |
| `src/my_hash_map.hpp` | Hash map written from scratch |
| `src/my_hash_set.hpp` | Hash set on top of it |
| `tests/longest_duplicate_substring_test.cpp` | Tests |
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

* [v1-compare-all-pairs-of-starts](../v1-compare-all-pairs-of-starts/README.md): Compare all pairs of starts (`O(n²)` time, `O(n)` space)
