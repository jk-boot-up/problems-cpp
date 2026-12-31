# 8. String to Integer (atoi) — v1: Single pass with clamping

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Strings &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/string-to-integer-atoi/)

## Problem

Convert a string to a 32-bit signed integer:
1. skip leading spaces; 2. read an optional `+` or `-`; 3. read digits until a non-digit (ignore the rest);
4. if no digits were read the result is 0; 5. clamp to `[-2^31, 2^31 - 1]`.

**Example**
```
"42" → 42,   "   -042" → -42,   "1337c0d3" → 1337,   "0-1" → 0,   "words and 987" → 0
```

**Constraints**
* `0 <= s.length <= 200`

## Approach: Single pass with clamping

> Skip spaces, read an optional sign, then digits, clamping to the 32-bit range as soon as it would overflow.

**Careful scanning.** Accumulate digits; before `result * 10 + d`, check `result > (MAX - d) / 10` and clamp according to the sign.

* Time: **O(n)** — one pass.
* Space: **O(1)** — a few variables.

## Project layout

| Path | Contents |
|------|----------|
| `src/string_to_integer.hpp` | Solution |
| `tests/string_to_integer_test.cpp` | Tests |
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

* [v2-state-machine](../v2-state-machine/README.md): State machine (`O(n)` time, `O(1)` space)
