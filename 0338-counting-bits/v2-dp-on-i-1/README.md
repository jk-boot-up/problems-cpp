# 338. Counting Bits — v2: DP on i >> 1

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Bit Manipulation &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/counting-bits/)

## Problem

For every `i` in `0..n`, return the number of `1` bits in its binary representation.

**Example**
```
n = 5 → [0,1,1,2,1,2]
```

**Constraints**
* `0 <= n <= 10^5`

**Follow-up:** O(n) without a built-in bit count.

## Approach: DP on i >> 1

> bits(i) = bits(i >> 1) + (i & 1): drop the last bit, which you already counted, then add it back.

**Reuse smaller answers.** `i >> 1` is `i` without its last bit and is smaller than `i`, so `ans[i] = ans[i >> 1] + (i & 1)`.

* Time: **O(n)** — O(1) per number.
* Space: **O(1)** — apart from the output.

## Project layout

| Path | Contents |
|------|----------|
| `src/counting_bits.hpp` | Solution |
| `tests/counting_bits_test.cpp` | Tests |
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

* [v1-count-each-number-alone](../v1-count-each-number-alone/README.md): Count each number alone (`O(n log n)` time, `O(1)` space)
