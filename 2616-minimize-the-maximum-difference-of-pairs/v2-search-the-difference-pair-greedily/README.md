# 2616. Minimize the Maximum Difference of Pairs — v2: Search the difference, pair greedily

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Binary Search &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimize-the-maximum-difference-of-pairs/)

## Problem

Form `p` pairs of indices, no index twice, so that the largest difference `|nums[i] - nums[j]|` of a pair is as small as possible. Return it (0 for `p = 0`).

**Example**
```
[10,1,2,7,1,3], p = 2 → 1
[4,2,1,2], p = 1      → 0
```

**Constraints**
* `1 <= nums.length <= 10^5`, `0 <= p <= n / 2`

## Approach: Search the difference, pair greedily

> For a limit, pairing sorted neighbours from left to right gives the most pairs.

**Binary search on the answer.** After sorting, good partners are neighbours. For a limit, go from left to right: if two neighbours differ by at most the limit, pair them and skip both, otherwise skip one. This greedy choice gives the largest number of pairs, and more limit never means fewer pairs.

* Time: **O(n log n + n log V)** — `V` is the range of values.
* Space: **O(1)** — besides sorting.

## Project layout

| Path | Contents |
|------|----------|
| `src/minimize_max_pair_difference.hpp` | Solution |
| `tests/minimize_max_pair_difference_test.cpp` | Tests |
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

* [v1-dp-over-pairs](../v1-dp-over-pairs/README.md): DP over pairs (`O(n · p)` time, `O(p)` space)
