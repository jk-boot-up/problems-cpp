# 709. To Lower Case — v1: Search in the alphabet

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Strings &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/to-lower-case/)

## Problem

Return `s` with every uppercase letter replaced by its lowercase version.

**Example**
```
"Hello" → "hello",   "LOVELY" → "lovely"
```

**Constraints**
* `1 <= s.length <= 100`; printable ASCII.

## Approach: Search in the alphabet

> Look up each letter in the large alphabet and take its partner.

**Two alphabets.** This does not need to know how letters are stored. Characters that do not occur among the capital letters stay as they are.

* Time: **O(n)** — at most 26 comparisons per letter.
* Space: **O(n)** — the result.

## Project layout

| Path | Contents |
|------|----------|
| `src/to_lower_case.hpp` | Solution |
| `tests/to_lower_case_test.cpp` | Tests |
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

* [v2-character-arithmetic](../v2-character-arithmetic/README.md): Character arithmetic (`O(n)` time, `O(n)` space)
