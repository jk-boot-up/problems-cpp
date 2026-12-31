# 1588. Sum of All Odd Length Subarrays — v2: Contribution counting

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/sum-of-all-odd-length-subarrays/)

## Problem

Return the sum of all elements of all **odd-length** subarrays of `arr`.

**Example**
```
[1,4,2,5,3] → 58
[1,2]       → 3
[10,11,12]  → 66
```

**Constraints**
* `1 <= arr.length <= 100`

## Approach: Contribution counting

> Count how many odd-length subarrays contain each element and add value × count.

**Contribution.** Element `i` is in `(i + 1) · (n - i)` subarrays (choose a start at or before it and an end at or after it). Of these,
`((i + 1) · (n - i) + 1) / 2` have odd length. Add `arr[i]` times that count.

* Time: **O(n)** — one multiplication per number.
* Space: **O(1)**.

## Project layout

| Path | Contents |
|------|----------|
| `src/sum_odd_length_subarrays.hpp` | Solution |
| `tests/sum_odd_length_subarrays_test.cpp` | Tests |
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

* [v1-prefix-sums-over-every-odd-length](../v1-prefix-sums-over-every-odd-length/README.md): Prefix sums over every odd length (`O(n²)` time, `O(n)` space)
