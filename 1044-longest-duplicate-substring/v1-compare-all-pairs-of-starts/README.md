# 1044. Longest Duplicate Substring — v1: Compare all pairs of starts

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

## Approach: Compare all pairs of starts

> Compute the common length of any two suffixes with dynamic programming.

**Common prefixes.** `same[j]` is the length of the common beginning of the suffixes at `i` and `j`: one more than for `i + 1` and `j + 1` if the letters are equal. Going from right to left, one row is enough. The largest value over `i < j` is the answer.

* Time: **O(n²)** — all pairs.
* Space: **O(n)** — one row.

## Project layout

| Path | Contents |
|------|----------|
| `src/longest_duplicate_substring.hpp` | Solution |
| `tests/longest_duplicate_substring_test.cpp` | Tests |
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

* [v2-binary-search-with-a-rolling-hash](../v2-binary-search-with-a-rolling-hash/README.md): Binary search with a rolling hash (`O(n log n)` time, `O(n)` space)
