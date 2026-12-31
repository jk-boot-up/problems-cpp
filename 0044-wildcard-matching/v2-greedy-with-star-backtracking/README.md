# 44. Wildcard Matching — v2: Greedy with star backtracking

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Multidimensional DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/wildcard-matching/)

## Problem

Implement full-string wildcard matching where `?` matches any single character and `*` matches any sequence (including empty).

**Example**
```
s = "aa", p = "a"    → false
s = "aa", p = "*"    → true
s = "cb", p = "?a"   → false
s = "adceb", p = "*a*b" → true
```

**Constraints**
* `0 <= s.length, p.length <= 2000`

## Approach: Greedy with star backtracking

> Greedy with backtracking to the last '*': let the star absorb one more character whenever a mismatch occurs.

**Greedy.** Walk `i` in `s` and `j` in `p`. On a direct match or `?`, advance both. On `*`, remember its position and the current `i`, and
advance `j` (the star matches nothing for now). On a mismatch after a star, let the star match one more character: `i = ++mark`,
`j = star + 1`. Finally skip trailing stars.

* Time: **O(m·n)** — worst case, though usually close to linear.
* Space: **O(1)** — a few indices.

## Project layout

| Path | Contents |
|------|----------|
| `src/wildcard_matching.hpp` | Solution |
| `tests/wildcard_matching_test.cpp` | Tests |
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

* [v1-dp-table](../v1-dp-table/README.md): DP table (`O(m·n)` time, `O(m·n)` space)
