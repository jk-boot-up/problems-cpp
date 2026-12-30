# 873. Length of Longest Fibonacci Subsequence — v1: Follow every starting pair

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Multidimensional DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/length-of-longest-fibonacci-subsequence/)

## Problem

`arr` is strictly increasing. Return the length of the longest subsequence of at least three elements in which each element from the third on is the sum of the two before it, or 0.

**Example**
```
[1,2,3,4,5,6,7,8]   → 5   (1,2,3,5,8)
[1,3,7,11,12,14,18] → 3
```

**Constraints**
* `3 <= arr.length <= 1000`

## Approach: Follow every starting pair

> The first two elements determine the whole sequence; look up the next one in a set.

**Hash set.** The values at least double every two steps, so a sequence has at most about 43 elements up to `10^9`. Follow each pair until the next sum is missing.

* Time: **O(n² log V)** — `V` is the largest value.
* Space: **O(n)** — the set.

Hash lookups use `MyHashMap` / `MyHashSet`, our own hash table (bucket array, chaining, resizing), instead of `std::unordered_map`.

## Project layout

| Path | Contents |
|------|----------|
| `src/longest_fibonacci_subsequence.hpp` | Solution |
| `src/my_hash_map.hpp` | Hash map written from scratch |
| `src/my_hash_set.hpp` | Hash set on top of it |
| `tests/longest_fibonacci_subsequence_test.cpp` | Tests |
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

* [v2-dp-over-the-last-two-elements](../v2-dp-over-the-last-two-elements/README.md): DP over the last two elements (`O(n²)` time, `O(n²)` space)
