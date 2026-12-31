# 1163. Last Substring in Lexicographical Order — v1: Compare all suffixes

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Two Pointers &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/last-substring-in-lexicographical-order/)

## Problem

Return the substring of `s` that comes last in alphabetical order.

**Example**
```
"abab"     → "bab"
"leetcode" → "tcode"
```

**Constraints**
* `1 <= s.length <= 4 * 10^5`

## Approach: Compare all suffixes

> Keep the largest suffix while going through all starts.

**Direct comparison.** Compare the suffix at every start with the best one, without copying.

* Time: **O(n²)** — `n` comparisons that may take O(n), for example with equal letters.
* Space: **O(1)** — besides the result.

## Project layout

| Path | Contents |
|------|----------|
| `src/last_substring.hpp` | Solution |
| `tests/last_substring_test.cpp` | Tests |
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

* [v2-compare-two-candidates](../v2-compare-two-candidates/README.md): Compare two candidates (`O(n)` time, `O(1)` space)
