# 1888. Minimum Number of Flips to Make the Binary String Alternating — v1: Count for each rotation

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Sliding Window &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-number-of-flips-to-make-the-binary-string-alternating/)

## Problem

Two operations are allowed on the binary string `s`: move the first character to the end (free), or flip any character (cost 1). Return the lowest cost to make `s` alternating.

**Example**
```
"111000" → 2
"010"    → 0
"1110"   → 1
```

**Constraints**
* `1 <= s.length <= 10^5`

## Approach: Count for each rotation

> Compare every rotation with the pattern from the start.

**Brute force.** `(r + i) mod n` reads the rotated string without building it.

* Time: **O(n²)** — `n` rotations with `n` comparisons each.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/alternating_rotation.hpp` | Solution |
| `tests/alternating_rotation_test.cpp` | Tests |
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

* [v2-rotate-the-counter-not-the-string](../v2-rotate-the-counter-not-the-string/README.md): Rotate the counter, not the string (`O(n)` time, `O(1)` space)
