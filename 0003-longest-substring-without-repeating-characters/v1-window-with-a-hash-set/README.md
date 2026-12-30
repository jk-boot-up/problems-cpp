# 3. Longest Substring Without Repeating Characters — v1: Window with a hash set

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Sliding Window &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/longest-substring-without-repeating-characters/)

## Problem

Given a string `s`, return the length of the longest **substring** (contiguous) that contains no repeated characters.

**Example 1**
```
Input:  s = "abcabcbb"
Output: 3   ("abc")
```

**Example 2**
```
Input:  s = "bbbbb"
Output: 1
```

**Example 3**
```
Input:  s = "pwwkew"
Output: 3   ("wke"; "pwke" is a subsequence, not a substring)
```

**Constraints**
* `0 <= s.length <= 5 * 10^4`; letters, digits, symbols and spaces.

## Approach: Window with a hash set

> Grow the window on the right; while the new character is already inside, shrink from the left.

**Sliding window with a set.** The set holds the window's characters. Before adding `s[right]`, remove `s[left]` and advance
`left` until `s[right]` is no longer in the set.

* Time: **O(n)** — each character is added once and removed at most once.
* Space: **O(k)** — the set holds at most k distinct characters.

Hash lookups use `MyHashMap` / `MyHashSet`, our own hash table (bucket array, chaining, resizing), instead of `std::unordered_map`.

## Project layout

| Path | Contents |
|------|----------|
| `src/longest_substring.hpp` | Solution |
| `src/my_hash_map.hpp` | Hash map written from scratch |
| `src/my_hash_set.hpp` | Hash set on top of it |
| `tests/longest_substring_test.cpp` | Tests |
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

* [v2-window-with-last-seen-index](../v2-window-with-last-seen-index/README.md): Window with last-seen index (`O(n)` time, `O(k)` space)
