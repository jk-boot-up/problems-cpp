# 1796. Second Largest Digit in a String — v2: Keep the two largest

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Strings &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/second-largest-digit-in-a-string/)

## Problem

Return the second largest different digit that occurs in `s`, or -1.

**Example**
```
"dfa12321afd" → 2
"abc1111"     → -1
```

**Constraints**
* `1 <= s.length <= 500`, lowercase letters and digits

## Approach: Keep the two largest

> Update the largest and the second largest digit in one pass.

**Two variables.** A digit above `first` pushes it down to `second`. A digit between the two replaces `second`. A digit equal to `first` must be ignored.

* Time: **O(n)** — one pass.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/second_largest_digit.hpp` | Solution |
| `tests/second_largest_digit_test.cpp` | Tests |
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

* [v1-mark-the-digits](../v1-mark-the-digits/README.md): Mark the digits (`O(n)` time, `O(1)` space)
