# 516. Longest Palindromic Subsequence — v1: Recursion from both ends

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Multidimensional DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/longest-palindromic-subsequence/)

## Problem

Return the length of the longest **palindromic subsequence** of `s`.

**Example**
```
"bbbab" → 4 ("bbbb"),   "cbbd" → 2 ("bb")
```

**Constraints**
* `1 <= s.length <= 1000`

## Approach: Recursion from both ends

> Equal ends count together; otherwise, drop one of them.

**Direct translation.** For the part from `i` to `j`: equal ends belong to the palindrome and add 2. If they differ, solve the part without the left or without the right letter. The same parts appear many times.

* Time: **O(2ⁿ)** — two calls per difference.
* Space: **O(n)** — recursion depth.

## Project layout

| Path | Contents |
|------|----------|
| `src/longest_palindromic_subsequence.hpp` | Solution |
| `tests/longest_palindromic_subsequence_test.cpp` | Tests |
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

* [v2-interval-dp](../v2-interval-dp/README.md): Interval DP (`O(n²)` time, `O(n²)` space)
