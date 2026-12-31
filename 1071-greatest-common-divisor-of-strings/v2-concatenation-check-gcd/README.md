# 1071. Greatest Common Divisor of Strings — v2: Concatenation check + gcd

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/greatest-common-divisor-of-strings/)

## Problem

`t` divides `s` if `s` is `t` repeated some number of times. Return the largest string that divides both `str1` and `str2`, or `""`.

**Example**
```
"ABCABC", "ABC" → "ABC",   "ABABAB", "ABAB" → "AB",   "LEET", "CODE" → ""
```

**Constraints**
* `1 <= str1.length, str2.length <= 1000`; uppercase letters.

## Approach: Concatenation check + gcd

> A common divisor exists only if s + t == t + s; then its length is gcd(|s|, |t|).

**Commuting strings.** If both are repetitions of some base `x`, then `str1 + str2` and `str2 + str1` are the same string; the converse
also holds. In that case the largest base has length `gcd(|str1|, |str2|)`.

* Time: **O(m + n)** — one concatenation comparison plus a gcd.
* Space: **O(m + n)** — the concatenations.

## Project layout

| Path | Contents |
|------|----------|
| `src/gcd_of_strings.hpp` | Solution |
| `tests/gcd_of_strings_test.cpp` | Tests |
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

* [v1-try-all-beginnings](../v1-try-all-beginnings/README.md): Try all beginnings (`O(min(m, n) · (m + n))` time, `O(m + n)` space)
