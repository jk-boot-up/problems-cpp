# 1668. Maximum Repeating Substring — v2: KMP and run lengths

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** String Matching &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-repeating-substring/)

## Problem

Return the largest `k` for which `word` repeated `k` times is a substring of `sequence` (0 if the word does not occur).

**Example**
```
"ababc", "ab" → 2
"ababc", "ba" → 1
"ababc", "ac" → 0
```

**Constraints**
* up to `100` letters each

## Approach: KMP and run lengths

> Find all ends of the word, then count how many of them follow each other at the right distance.

**Two steps in one pass.** KMP tells at every index whether the word ends here. If it does, the number of repetitions ending here is one more than the number that ended `word.size()` places earlier.

* Time: **O(n + m)** — `n` letters of the sequence, `m` of the word.
* Space: **O(n + m)** — prefix function and run lengths.

## Project layout

| Path | Contents |
|------|----------|
| `src/maximum_repeating.hpp` | Solution |
| `tests/maximum_repeating_test.cpp` | Tests |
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

* [v1-append-and-search](../v1-append-and-search/README.md): Append and search (`O(n³ / m)` time, `O(n)` space)
