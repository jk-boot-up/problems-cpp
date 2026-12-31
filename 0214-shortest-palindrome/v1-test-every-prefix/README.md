# 214. Shortest Palindrome — v1: Test every prefix

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** String Matching &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/shortest-palindrome/)

## Problem

Add characters in front of `s` to make it a palindrome. Return the shortest possible result.

**Example**
```
"aacecaaa" → "aaacecaaa"
"abcd"     → "dcbabcd"
```

**Constraints**
* `0 <= s.length <= 5 * 10^4`

## Approach: Test every prefix

> Check prefixes from the longest to the shortest until one is a palindrome.

**Two pointers.** For each end, compare characters from both sides. The first palindrome found is the longest.

* Time: **O(n²)** — up to n prefixes with up to n comparisons.
* Space: **O(n)** — the result.

## Project layout

| Path | Contents |
|------|----------|
| `src/shortest_palindrome.hpp` | Solution |
| `tests/shortest_palindrome_test.cpp` | Tests |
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

* [v2-kmp-on-s-reverse](../v2-kmp-on-s-reverse/README.md): KMP on s + reverse (`O(n)` time, `O(n)` space)
