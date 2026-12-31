# 205. Isomorphic Strings — v2: Two-way mapping

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Hashmap &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/isomorphic-strings/)

## Problem

Two strings `s` and `t` are **isomorphic** if the characters of `s` can be replaced to get `t`: every occurrence of a character
is replaced by the same character, and no two different characters map to the same character (a character may map to itself).

**Example 1**
```
Input:  s = "egg", t = "add"
Output: true
```

**Example 2**
```
Input:  s = "foo", t = "bar"
Output: false
```

**Example 3**
```
Input:  s = "paper", t = "title"
Output: true
```

**Constraints**
* `1 <= s.length <= 5 * 10^4`, `t.length == s.length`; any ASCII characters.

## Approach: Two-way mapping

> Map characters both ways (s→t and t→s); any conflicting mapping means not isomorphic.

**Two maps.** Walk both strings together. If `s[i]` already maps to something other than `t[i]`, or `t[i]` is already the image
of a different character, return `false`. Otherwise record both directions.

* Time: **O(n)** — one pass.
* Space: **O(1)** — two arrays of 256 entries.

## Project layout

| Path | Contents |
|------|----------|
| `src/isomorphic_strings.hpp` | Solution |
| `tests/isomorphic_strings_test.cpp` | Tests |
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

* [v1-compare-first-positions](../v1-compare-first-positions/README.md): Compare first positions (`O(n · a)` time, `O(1)` space)
