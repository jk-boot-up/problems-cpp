# 345. Reverse Vowels of a String — v2: Two pointers

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Two Pointers &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/reverse-vowels-of-a-string/)

## Problem

Reverse only the vowels (`a, e, i, o, u` in either case) of `s`.

**Example**
```
"IceCreAm" → "AceCreIm",   "leetcode" → "leotcede"
```

**Constraints**
* `1 <= s.length <= 3 * 10^5`; printable ASCII.

## Approach: Two pointers

> Two pointers move inward, skipping consonants, and swap each pair of vowels they stop on.

**Swap vowels from both ends.** Move `l` right and `r` left until each points at a vowel, swap, repeat.

* Time: **O(n)** — each character is visited once.
* Space: **O(n)** — the character array.

## Project layout

| Path | Contents |
|------|----------|
| `src/reverse_vowels.hpp` | Solution |
| `tests/reverse_vowels_test.cpp` | Tests |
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

* [v1-collect-the-vowels](../v1-collect-the-vowels/README.md): Collect the vowels (`O(n)` time, `O(n)` space)
