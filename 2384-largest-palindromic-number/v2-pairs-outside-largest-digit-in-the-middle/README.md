# 2384. Largest Palindromic Number — v2: Pairs outside, largest digit in the middle

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/largest-palindromic-number/)

## Problem

Form the largest possible palindrome from some digits of `num`, without a leading zero.

**Example**
```
"444947137" → "7449447"
"00009"     → "9"
```

**Constraints**
* `1 <= num.length <= 10^5`

## Approach: Pairs outside, largest digit in the middle

> Place pairs from 9 down to 0 on both sides; the largest single digit goes to the center.

**Length first, then size.** Every pair makes the number longer, so use all of them, the largest outside. Pairs of zeros are only allowed if another digit stands before them. Among the digits left over, the largest is the middle. If nothing can be used, only zeros exist: the answer is `"0"`.

* Time: **O(n)** — counting and building.
* Space: **O(n)** — the result.

## Project layout

| Path | Contents |
|------|----------|
| `src/largest_palindrome.hpp` | Solution |
| `tests/largest_palindrome_test.cpp` | Tests |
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

* [v1-sort-the-digits](../v1-sort-the-digits/README.md): Sort the digits (`O(n log n)` time, `O(n)` space)
