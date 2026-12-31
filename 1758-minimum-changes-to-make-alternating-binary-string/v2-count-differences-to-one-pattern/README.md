# 1758. Minimum Changes To Make Alternating Binary String — v2: Count differences to one pattern

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Strings &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-changes-to-make-alternating-binary-string/)

## Problem

One operation changes a `0` to `1` or vice versa. Return the smallest number of operations so that no two neighbours are equal.

**Example**
```
"0100" → 1
"10"   → 0
"1111" → 2
```

**Constraints**
* `1 <= s.length <= 10^4`

## Approach: Count differences to one pattern

> A position that is wrong for one pattern is right for the other.

**Two possible targets.** The result is `0101…` or `1010…`. Count the positions that differ from the first pattern. For the second pattern, exactly the other positions differ: `n - count`.

* Time: **O(n)** — one pass.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/alternating_binary_string.hpp` | Solution |
| `tests/alternating_binary_string_test.cpp` | Tests |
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

* [v1-dp-over-the-last-digit](../v1-dp-over-the-last-digit/README.md): DP over the last digit (`O(n)` time, `O(1)` space)
