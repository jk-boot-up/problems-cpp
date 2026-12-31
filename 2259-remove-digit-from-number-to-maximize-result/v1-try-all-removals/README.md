# 2259. Remove Digit From Number to Maximize Result — v1: Try all removals

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/remove-digit-from-number-to-maximize-result/)

## Problem

Remove exactly one occurrence of `digit` from `number` so that the result is as large as possible.

**Example**
```
"123", '3'  → "12"
"1231", '1' → "231"
"551", '5'  → "51"
```

**Constraints**
* `2 <= number.length <= 100`, digits 1 to 9

## Approach: Try all removals

> Build each possible result and keep the largest.

**Brute force.** All candidates have equal length, so comparing texts is the same as comparing numbers.

* Time: **O(n²)** — up to `n` candidates of length `n`.
* Space: **O(n)** — the candidates.

## Project layout

| Path | Contents |
|------|----------|
| `src/remove_digit.hpp` | Solution |
| `tests/remove_digit_test.cpp` | Tests |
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

* [v2-first-smaller-neighbour](../v2-first-smaller-neighbour/README.md): First smaller neighbour (`O(n)` time, `O(n)` space)
