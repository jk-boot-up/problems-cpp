# 2381. Shifting Letters II — v1: Shift letter by letter

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Prefix Sum &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/shifting-letters-ii/)

## Problem

`shifts[i] = [start, end, direction]` moves the letters from `start` to `end` (inclusive) one step forward (1) or backward (0) in the alphabet, wrapping around. Return the final string.

**Example**
```
"abc", [[0,1,0],[1,2,1],[0,2,1]] → "ace"
"dztz", [[0,0,0],[1,1,1]]        → "catz"
```

**Constraints**
* up to `5 * 10^4` letters and shifts

## Approach: Shift letter by letter

> Carry out every shift on the whole range.

**Direct simulation.** Change each letter of the range by one step.

* Time: **O(n · q)** — `q` shifts, up to `n` letters each.
* Space: **O(n)** — the character array.

## Project layout

| Path | Contents |
|------|----------|
| `src/shifting_letters.hpp` | Solution |
| `tests/shifting_letters_test.cpp` | Tests |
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

* [v2-difference-array](../v2-difference-array/README.md): Difference array (`O(n + q)` time, `O(n)` space)
