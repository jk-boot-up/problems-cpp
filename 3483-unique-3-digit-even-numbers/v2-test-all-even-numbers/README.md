# 3483. Unique 3-Digit Even Numbers — v2: Test all even numbers

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Enumeration &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/unique-3-digit-even-numbers/)

## Problem

Return how many different even three-digit numbers can be formed from the given digits. Each digit can be used as often as it occurs; no leading zero.

**Example**
```
[1,2,3,4] → 12
[0,2,2]   → 2   (202, 220)
[6,6,6]   → 1
```

**Constraints**
* `3` to `10` digits

## Approach: Test all even numbers

> Only 450 numbers are possible; check whether the digits are sufficient for each one.

**Turn the question around.** Count the available digits. For each even number from 100 to 998, take its digits from the stock and test that nothing becomes negative. Each number is tested once, so no duplicates are possible.

* Time: **O(1)** — 450 numbers, plus one pass over the digits.
* Space: **O(1)** — ten counters.

## Project layout

| Path | Contents |
|------|----------|
| `src/three_digit_even.hpp` | Solution |
| `tests/three_digit_even_test.cpp` | Tests |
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

* [v1-choose-three-places](../v1-choose-three-places/README.md): Choose three places (`O(n³)` time, `O(1)` space)
