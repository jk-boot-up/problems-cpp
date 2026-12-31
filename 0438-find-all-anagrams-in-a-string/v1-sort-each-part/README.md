# 438. Find All Anagrams in a String — v1: Sort each part

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Sliding Window &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-all-anagrams-in-a-string/)

## Problem

Return the start indices of all substrings of `s` that are anagrams of `p`, in any order.

**Example**
```
s = "cbaebabacd", p = "abc" → [0,6]
s = "abab", p = "ab"        → [0,1,2]
```

**Constraints**
* `1 <= s.length, p.length <= 3 * 10^4`; lowercase letters.

## Approach: Sort each part

> Compare the sorted letters of every part with the sorted pattern.

**Brute force.** Two texts are anagrams if their sorted letters are equal. Cut out each part of the length of `p` and sort it. Neighbouring parts share almost all letters, but nothing is reused.

* Time: **O(n · m log m)** — `m` is the length of `p`.
* Space: **O(m)** — one part.

## Project layout

| Path | Contents |
|------|----------|
| `src/find_all_anagrams.hpp` | Solution |
| `tests/find_all_anagrams_test.cpp` | Tests |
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

* [v2-fixed-sliding-window-with-counts](../v2-fixed-sliding-window-with-counts/README.md): Fixed sliding window with counts (`O(n)` time, `O(1)` space)
