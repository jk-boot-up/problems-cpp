# 2062. Count Vowel Substrings of a String — v2: Last position of each vowel

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Sliding Window &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/count-vowel-substrings-of-a-string/)

## Problem

Count the substrings of `word` that consist only of vowels and contain all five vowels.

**Example**
```
"aeiouu"        → 2
"unicornarihan" → 0
"cuaieuouac"    → 7
```

**Constraints**
* `1 <= word.length <= 100`

## Approach: Last position of each vowel

> A vowel stretch ending here is complete for every start up to the oldest of the five last positions.

**The oldest last position.** Remember where the current run of vowels began and the last index of each vowel. For the end `i`, a start `s` works if it is inside the run and not after the smallest of the five last positions. That gives
`oldest - runStart + 1` substrings, if positive.

* Time: **O(n)** — five lookups per character.
* Space: **O(1)** — five positions.

## Project layout

| Path | Contents |
|------|----------|
| `src/count_vowel_substrings.hpp` | Solution |
| `tests/count_vowel_substrings_test.cpp` | Tests |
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

* [v1-extend-from-every-start](../v1-extend-from-every-start/README.md): Extend from every start (`O(n²)` time, `O(1)` space)
