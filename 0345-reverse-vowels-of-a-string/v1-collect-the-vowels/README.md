# 345. Reverse Vowels of a String — v1: Collect the vowels

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Two Pointers &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/reverse-vowels-of-a-string/)

## Problem

Reverse only the vowels (`a, e, i, o, u` in either case) of `s`.

**Example**
```
"IceCreAm" → "AceCreIm",   "leetcode" → "leotcede"
```

**Constraints**
* `1 <= s.length <= 3 * 10^5`; printable ASCII.

## Approach: Collect the vowels

> Take all vowels out and put them back in opposite order.

**Stack.** The first pass pushes all vowels. In the second pass, every place with a vowel gets the top of the stack, which is the last one not used yet.

* Time: **O(n)** — two passes.
* Space: **O(n)** — stack and result.

## Project layout

| Path | Contents |
|------|----------|
| `src/reverse_vowels.hpp` | Solution |
| `src/container_utils.hpp` | `takeTop`, `takeFront`, `takeBack`: read and remove in one call |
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

* [v2-two-pointers](../v2-two-pointers/README.md): Two pointers (`O(n)` time, `O(n)` space)
