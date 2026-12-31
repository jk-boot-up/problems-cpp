# 712. Minimum ASCII Delete Sum for Two Strings — v2: DP over suffixes

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Dynamic Programming &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-ascii-delete-sum-for-two-strings/)

## Problem

Return the lowest total ASCII value of characters deleted from `s1` and `s2` to make the two strings equal.

**Example**
```
"sea", "eat"      → 231   (delete 's' = 115 and 't' = 116)
"delete", "leet"  → 403
```

**Constraints**
* `1 <= length <= 1000`, lower-case letters

## Approach: DP over suffixes

> Edit-distance style DP where deleting a character costs its ASCII code.

**DP.** `dp[i][j]` is the cost to make the prefixes `s1[0..i)` and `s2[0..j)` equal. Equal last characters cost nothing:
`dp[i-1][j-1]`. Otherwise delete one of them: `min(dp[i-1][j] + s1[i-1], dp[i][j-1] + s2[j-1])`. The first row and column delete
everything.

* Time: **O(mn)** — one step for each pair of letters.
* Space: **O(n)** — one row.

## Project layout

| Path | Contents |
|------|----------|
| `src/minimum_delete_sum.hpp` | Solution |
| `tests/minimum_delete_sum_test.cpp` | Tests |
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

* [v1-keep-the-most-valuable-common-part](../v1-keep-the-most-valuable-common-part/README.md): Keep the most valuable common part (`O(m · n)` time, `O(m · n)` space)
