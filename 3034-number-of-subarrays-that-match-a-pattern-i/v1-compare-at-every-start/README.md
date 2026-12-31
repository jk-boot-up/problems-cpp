# 3034. Number of Subarrays That Match a Pattern I — v1: Compare at every start

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** String Matching &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/number-of-subarrays-that-match-a-pattern-i/)

## Problem

`pattern[k]` is 1, 0 or -1 for "next element is larger, equal, smaller". Return how many subarrays of `nums` of length `m + 1` match the pattern of length `m`.

**Example**
```
[1,2,3,4,5,6], pattern = [1,1]       → 4
[1,4,4,1,3,5,5,3], pattern = [1,0,-1] → 2
```

**Constraints**
* `2 <= n <= 100`, `1 <= m < n`

## Approach: Compare at every start

> Check the whole pattern for each start.

**Brute force.** Stop at the first difference.

* Time: **O(n · m)** — up to `m` comparisons per start.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/match_pattern.hpp` | Solution |
| `tests/match_pattern_test.cpp` | Tests |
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

* [v2-search-with-the-kmp-algorithm](../v2-search-with-the-kmp-algorithm/README.md): Search with the KMP algorithm (`O(n + m)` time, `O(m)` space)
