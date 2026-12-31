# 989. Add to Array-Form of Integer — v1: Add two digit lists

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Array &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/add-to-array-form-of-integer/)

## Problem

`num` holds the digits of an integer from left to right. Return the digits of `num + k`.

**Example**
```
[1,2,0,0], k = 34 → [1,2,3,4]
[2,7,4], k = 181  → [4,5,5]
[2,1,5], k = 806  → [1,0,2,1]
```

**Constraints**
* up to `10^4` digits, `1 <= k <= 10^4`

## Approach: Add two digit lists

> Split k into digits as well and add two numbers in digit form.

**Written addition.** C++ has no type for numbers of any length. Bring both numbers into the same form, a list of digits with the lowest first, and add them digit by digit with a carry.

* Time: **O(n)** — each digit once.
* Space: **O(n)** — the digits of both numbers.

## Project layout

| Path | Contents |
|------|----------|
| `src/add_to_array_form.hpp` | Solution |
| `tests/add_to_array_form_test.cpp` | Tests |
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

* [v2-the-number-is-the-carry](../v2-the-number-is-the-carry/README.md): The number is the carry (`O(n + log k)` time, `O(1)` space)
