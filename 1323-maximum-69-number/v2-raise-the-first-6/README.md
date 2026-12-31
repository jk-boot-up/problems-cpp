# 1323. Maximum 69 Number — v2: Raise the first 6

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-69-number/)

## Problem

`num` consists of the digits 6 and 9. Change at most one digit (6 to 9 or 9 to 6) to get the largest number.

**Example**
```
9669 → 9969
9996 → 9999
9999 → 9999
```

**Constraints**
* `1 <= num <= 10^4`

## Approach: Raise the first 6

> The leftmost 6 has the largest place value; turning it into 9 adds the most.

**Arithmetic only.** Go through the digits from the right and remember the place value of the last 6 seen: it is the leftmost one. Adding 3 times this value turns it into 9. If there is no 6, the value stays 0.

* Time: **O(log n)** — one step per digit.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/maximum69_number.hpp` | Solution |
| `tests/maximum69_number_test.cpp` | Tests |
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

* [v1-replace-in-the-string](../v1-replace-in-the-string/README.md): Replace in the string (`O(log n)` time, `O(log n)` space)
