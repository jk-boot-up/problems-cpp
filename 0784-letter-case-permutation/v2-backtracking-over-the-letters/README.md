# 784. Letter Case Permutation — v2: Backtracking over the letters

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Backtracking &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/letter-case-permutation/)

## Problem

Each letter of `s` may become lower or upper case. Return all possible strings in any order.

**Example**
```
"a1b2" → ["a1b2","a1B2","A1b2","A1B2"]
"3z4"  → ["3z4","3Z4"]
```

**Constraints**
* `1 <= s.length <= 12`, letters and digits

## Approach: Backtracking over the letters

> Every letter doubles the number of results; digits only pass through.

**One array, two choices.** Go through the positions. At a letter, continue once with the lower and once with the upper case; the bit 32 is the only difference between the two. At the end, the array is one result.

* Time: **O(n · 2^k)** — `k` letters, each result is copied.
* Space: **O(n)** — array and recursion, besides the result.

## Project layout

| Path | Contents |
|------|----------|
| `src/letter_case_permutation.hpp` | Solution |
| `tests/letter_case_permutation_test.cpp` | Tests |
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

* [v1-grow-a-list](../v1-grow-a-list/README.md): Grow a list (`O(n · 2^k)` time, `O(n · 2^k)` space)
