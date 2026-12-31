# 896. Monotonic Array — v1: Compare with the overall direction

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Array &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/monotonic-array/)

## Problem

Return whether `nums` never falls or never rises.

**Example**
```
[1,2,2,3] → true
[6,5,4,4] → true
[1,3,2]   → false
```

**Constraints**
* `1 <= nums.length <= 10^5`

## Approach: Compare with the overall direction

> First and last element tell the only possible direction; check it in one pass.

**Direction first.** If the last element is at least as large as the first, the array can only be rising, otherwise only falling. Stop at the first pair that contradicts it.

* Time: **O(n)** — one pass, with an early exit.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/monotonic_array.hpp` | Solution |
| `tests/monotonic_array_test.cpp` | Tests |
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

* [v2-rule-out-both-directions](../v2-rule-out-both-directions/README.md): Rule out both directions (`O(n)` time, `O(1)` space)
