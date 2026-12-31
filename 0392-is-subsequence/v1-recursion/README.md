# 392. Is Subsequence — v1: Recursion

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Two Pointers &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/is-subsequence/)

## Problem

Return `true` if `s` is a **subsequence** of `t`: that is, `s` can be formed by deleting some (possibly zero) characters
of `t` without changing the order of the rest.

**Example 1**
```
Input:  s = "abc", t = "ahbgdc"
Output: true
```

**Example 2**
```
Input:  s = "axc", t = "ahbgdc"
Output: false
```

**Constraints**
* `0 <= s.length <= 100`, `0 <= t.length <= 10^4`, lowercase letters only.

## Approach: Recursion

> Compare the first characters and continue with the rests.

**Two rules.** An empty `s` is always contained. If the first characters are equal, both move on; otherwise, only `t` does.

* Time: **O(n)** — `n` is the length of `t`; one call per character.
* Space: **O(n)** — recursion depth.

## Project layout

| Path | Contents |
|------|----------|
| `src/is_subsequence.hpp` | Solution |
| `tests/is_subsequence_test.cpp` | Tests |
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

* [v2-two-pointers](../v2-two-pointers/README.md): Two pointers (`O(n)` time, `O(1)` space)
* [v3-positions-of-each-letter](../v3-positions-of-each-letter/README.md): Positions of each letter (`O(n + m log n)` time, `O(n)` space)
