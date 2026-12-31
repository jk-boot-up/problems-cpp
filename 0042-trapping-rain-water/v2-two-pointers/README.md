# 42. Trapping Rain Water — v2: Two pointers

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Array / String &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/trapping-rain-water/)

## Problem

`height[i]` is the height of a bar of width 1. After it rains, how many units of water are trapped between the bars?

**Example 1**
```
Input:  height = [0,1,0,2,1,0,1,3,2,1,2,1]
Output: 6
```

**Example 2**
```
Input:  height = [4,2,0,3,2,5]
Output: 9
```

**Constraints**
* `1 <= n <= 2 * 10^4`
* `0 <= height[i] <= 10^5`

## Approach: Two pointers

> Water above a bar is limited by the lower of the tallest walls on each side; two pointers always move the lower side.

**Two pointers.** Water at `i` is `min(maxLeft, maxRight) - height[i]`. Keep `l` and `r` at the ends with running `leftMax` and
`rightMax`. If `leftMax < rightMax`, the left side is the bottleneck for `l`, so its water is exactly `leftMax - height[l]`.
Add it and move `l` right. Otherwise do the same on the right.

* Time: **O(n)** — each bar is visited once.
* Space: **O(1)** — two pointers and two maxima.

## Project layout

| Path | Contents |
|------|----------|
| `src/trapping_rain_water.hpp` | Solution |
| `tests/trapping_rain_water_test.cpp` | Tests |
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

* [v1-prefix-suffix-maximum-arrays](../v1-prefix-suffix-maximum-arrays/README.md): Prefix / suffix maximum arrays (`O(n)` time, `O(n)` space)
