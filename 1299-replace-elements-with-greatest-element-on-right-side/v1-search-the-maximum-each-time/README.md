# 1299. Replace Elements with Greatest Element on Right Side — v1: Search the maximum each time

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Arrays & Hashing &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/replace-elements-with-greatest-element-on-right-side/)

## Problem

Replace every element with the greatest element to its right, and the last element with `-1`.

**Example**
```
[17,18,5,4,6,1] → [18,6,6,6,1,-1],   [400] → [-1]
```

**Constraints**
* `1 <= arr.length <= 10^4`

## Approach: Search the maximum each time

> Go through all numbers on the right for every place.

**Brute force.** The old value of a place is not needed by the places behind it, so the array can be changed from left to right.

* Time: **O(n²)** — a search for each place.
* Space: **O(1)** — in place.

## Project layout

| Path | Contents |
|------|----------|
| `src/replace_with_greatest_on_right.hpp` | Solution |
| `tests/replace_with_greatest_on_right_test.cpp` | Tests |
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

* [v2-right-to-left-running-maximum](../v2-right-to-left-running-maximum/README.md): Right-to-left running maximum (`O(n)` time, `O(1)` space)
