# 1930. Unique Length-3 Palindromic Subsequences — v1: First and last occurrence

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Bit Manipulation &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/unique-length-3-palindromic-subsequences/)

## Problem

Return how many different palindromes of length 3 are subsequences of `s`.

**Example**
```
"aabca"   → 3   (aba, aaa, aca)
"adc"     → 0
"bbcbaba" → 4
```

**Constraints**
* `3 <= s.length <= 10^5`, lowercase letters

## Approach: First and last occurrence

> For each outer letter, count the different letters between its first and last occurrence.

**Outer letter first.** The widest possible frame contains all possible middle letters. There are only 26 frames.

* Time: **O(26 · n)** — one pass per letter.
* Space: **O(1)** — a mask of 26 bits.

## Project layout

| Path | Contents |
|------|----------|
| `src/palindromic_subsequences.hpp` | Solution |
| `tests/palindromic_subsequences_test.cpp` | Tests |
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

* [v2-letters-on-both-sides](../v2-letters-on-both-sides/README.md): Letters on both sides (`O(n)` time, `O(1)` space)
