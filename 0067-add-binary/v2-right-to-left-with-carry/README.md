# 67. Add Binary — v2: Right-to-left with carry

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Bit Manipulation &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/add-binary/)

## Problem

Given two binary strings `a` and `b`, return their sum as a binary string.

**Example**
```
a = "11",   b = "1"    → "100"
a = "1010", b = "1011" → "10101"
```

**Constraints**
* `1 <= a.length, b.length <= 10^4`; no leading zeros except "0" itself.

## Approach: Right-to-left with carry

> Add digit by digit from the right with a carry, exactly like on paper.

**Schoolbook addition.** Walk both strings from the end; `sum = carry + bitA + bitB`; append `sum % 2`, carry `sum / 2`. Reverse at the end.

* Time: **O(max(m, n))** — one step per digit.
* Space: **O(max(m, n))** — the result builder.

## Project layout

| Path | Contents |
|------|----------|
| `src/add_binary.hpp` | Solution |
| `tests/add_binary_test.cpp` | Tests |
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

* [v1-large-integers](../v1-large-integers/README.md): Large integers (`O(n)` time, `O(n)` space)
