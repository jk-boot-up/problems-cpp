# 583. Delete Operation for Two Strings — v2: Longest common subsequence

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Dynamic Programming &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/delete-operation-for-two-strings/)

## Problem

Return the minimum number of single-character deletions (from either string) needed to make `word1` and `word2` equal.

**Example**
```
"sea", "eat"       → 2   (delete 's' and 't')
"leetcode", "etco" → 4
```

**Constraints**
* `1 <= length <= 500`, lower-case letters

## Approach: Longest common subsequence

> Keep the longest common subsequence and delete everything else.

**LCS.** What survives in both strings is a common subsequence; to delete as little as possible, keep the longest one. Compute the LCS
length with the standard table (`dp[i][j] = dp[i-1][j-1] + 1` on a match, else the max of the two neighbours) using one row. Answer:
`m + n - 2 · LCS`.

* Time: **O(mn)** — one step for each pair of letters.
* Space: **O(n)** — one row.

## Project layout

| Path | Contents |
|------|----------|
| `src/delete_operation_two_strings.hpp` | Solution |
| `tests/delete_operation_two_strings_test.cpp` | Tests |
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

* [v1-table-of-deletions](../v1-table-of-deletions/README.md): Table of deletions (`O(m · n)` time, `O(m · n)` space)
