# 717. 1-bit and 2-bit Characters — v1: Count the ones at the end

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Array &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/1-bit-and-2-bit-characters/)

## Problem

Characters are encoded as `0`, `10` or `11`. `bits` ends with 0. Return whether the last character must be the single `0`.

**Example**
```
[1,0,0]   → true
[1,1,1,0] → false
```

**Constraints**
* `1 <= bits.length <= 1000`

## Approach: Count the ones at the end

> Only the ones directly before the last 0 matter.

**Parity.** Every 0 ends a character. After the last 0 before them, the ones pair up as `11`. If their number is even, the final 0 stands alone; if it is odd, the last 1 takes it.

* Time: **O(n)** — in the worst case; often much shorter.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/one_bit_character.hpp` | Solution |
| `tests/one_bit_character_test.cpp` | Tests |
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

* [v2-jump-over-the-characters](../v2-jump-over-the-characters/README.md): Jump over the characters (`O(n)` time, `O(1)` space)
