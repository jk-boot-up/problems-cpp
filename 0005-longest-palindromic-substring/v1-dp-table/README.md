# 5. Longest Palindromic Substring — v1: DP table

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Multidimensional DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/longest-palindromic-substring/)

## Problem

Return the longest **palindromic substring** of `s`.

**Example**
```
"babad" → "bab" (or "aba"),   "cbbd" → "bb"
```

**Constraints**
* `1 <= s.length <= 1000`; digits and English letters.

## Approach: DP table

> s[i..j] is a palindrome if its ends match and s[i+1..j−1] is a palindrome.

**Interval DP.** `pal[i][j] = s[i] == s[j] && (j - i < 2 || pal[i+1][j-1])`. Fill by increasing length and remember the longest true cell.

* Time: **O(n²)** — every (i, j) pair once.
* Space: **O(n²)** — the boolean table.

## Project layout

| Path | Contents |
|------|----------|
| `src/longest_palindromic_substring.hpp` | Solution |
| `tests/longest_palindromic_substring_test.cpp` | Tests |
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

* [v2-expand-around-centre](../v2-expand-around-centre/README.md): Expand around centre (`O(n²)` time, `O(1)` space)
