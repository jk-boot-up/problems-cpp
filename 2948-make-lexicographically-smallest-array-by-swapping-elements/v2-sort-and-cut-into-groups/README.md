# 2948. Make Lexicographically Smallest Array by Swapping Elements — v2: Sort and cut into groups

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Sorting &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/make-lexicographically-smallest-array-by-swapping-elements/)

## Problem

You may swap `nums[i]` and `nums[j]` if they differ by at most `limit`, any number of times. Return the smallest array (compared from the left) you can reach.

**Example**
```
[1,5,3,9,8], limit = 2       → [1,3,5,8,9]
[1,7,6,18,2,1], limit = 3    → [1,6,7,18,1,2]
[1,7,28,19,10], limit = 3    → [1,7,28,19,10]
```

**Constraints**
* `1 <= nums.length <= 10^5`, `1 <= nums[i], limit <= 10^9`

## Approach: Sort and cut into groups

> In sorted order, values belong to one group as long as neighbours differ by at most the limit; each group can be arranged freely.

**Groups of exchangeable values.** Chains of allowed swaps connect all values of a group, so inside its positions any order is possible. Sort the indices by value and cut where the gap exceeds the limit. For each group, sort its positions and give them the values in
ascending order.

* Time: **O(n log n)** — sorting values, and positions within groups.
* Space: **O(n)** — the index order.

## Project layout

| Path | Contents |
|------|----------|
| `src/smallest_array_by_swapping.hpp` | Solution |
| `tests/smallest_array_by_swapping_test.cpp` | Tests |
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

* [v1-repeated-allowed-swaps](../v1-repeated-allowed-swaps/README.md): Repeated allowed swaps (`O(n³)` time, `O(1)` space)
