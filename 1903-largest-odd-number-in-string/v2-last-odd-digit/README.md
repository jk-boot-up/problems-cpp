# 1903. Largest Odd Number in String — v2: Last odd digit

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/largest-odd-number-in-string/)

## Problem

Return the largest odd number that is a non-empty substring of `num`, or `""` if there is none.

**Example**
```
"52"    → "5"
"4206"  → ""
"35427" → "35427"
```

**Constraints**
* `1 <= num.length <= 10^5`, no leading zeros

## Approach: Last odd digit

> The best substring starts at the beginning and ends at the last odd digit.

**Search from the end.** A number is odd exactly if its last digit is odd. Among all substrings with an odd end, the longest is the largest, since there are no leading zeros. So remove even digits from the end.

* Time: **O(n)** — at most one pass.
* Space: **O(1)** — besides the result.

## Project layout

| Path | Contents |
|------|----------|
| `src/largest_odd_number.hpp` | Solution |
| `tests/largest_odd_number_test.cpp` | Tests |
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

* [v1-test-all-substrings](../v1-test-all-substrings/README.md): Test all substrings (`O(n³)` time, `O(n)` space)
