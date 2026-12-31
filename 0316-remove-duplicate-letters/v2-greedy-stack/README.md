# 316. Remove Duplicate Letters — v2: Greedy stack

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Monotonic Stack &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/remove-duplicate-letters/)

## Problem

Remove duplicate letters from `s` so that every letter appears exactly once and the result is the smallest possible in alphabetical order.

**Example**
```
"bcabc"    → "abc"
"cbacdcbc" → "acdb"
```

**Constraints**
* `1 <= s.length <= 10^4`, lowercase letters

## Approach: Greedy stack

> Drop a larger letter from the end of the result if it comes again later.

**Rising stack with a safety check.** Build the result letter by letter. Skip letters already in it. Before adding a letter, pop the last one while it is larger *and* occurs again later,
because it can be added back after the smaller letter.

* Time: **O(n)** — each letter is pushed and popped at most once.
* Space: **O(1)** — at most 26 letters.

## Project layout

| Path | Contents |
|------|----------|
| `src/remove_duplicate_letters.hpp` | Solution |
| `tests/remove_duplicate_letters_test.cpp` | Tests |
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

* [v1-pick-the-best-first-letter](../v1-pick-the-best-first-letter/README.md): Pick the best first letter (`O(26 · n)` time, `O(n)` space)
