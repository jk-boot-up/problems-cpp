# 459. Repeated Substring Pattern — v1: Doubled-string trick

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** String &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/repeated-substring-pattern/)

## Problem

Return `true` if `s` can be built by repeating one of its substrings two or more times.

**Example**
```
"abab"         → true   ("ab" × 2)
"aba"          → false
"abcabcabcabc" → true
```

**Constraints**
* `1 <= s.length <= 10^4`

## Approach: Doubled-string trick

> s is a repetition iff it appears inside (s + s) with the first and last characters removed.

**Rotation.** If `s` is built from a repeated block, rotating it by the block length gives `s` back, so `s` occurs inside `s + s` at a
position other than `0` and `n`. Cutting off the first and last characters removes exactly those two trivial matches.

* Time: **O(n²)** — `std::string::find` worst case (O(n) with a linear matcher).
* Space: **O(n)** — the doubled string.

## Project layout

| Path | Contents |
|------|----------|
| `src/repeated_substring_pattern.hpp` | Solution |
| `tests/repeated_substring_pattern_test.cpp` | Tests |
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

* [v2-kmp-prefix-function](../v2-kmp-prefix-function/README.md): KMP prefix function (`O(n)` time, `O(n)` space)
