# 2616. Minimize the Maximum Difference of Pairs — v1: DP over pairs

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

## Approach: DP over pairs

> For each prefix and number of pairs, compute the smallest possible maximum.

**Pair or skip.** With the first `i` sorted numbers, either the last one stays alone, or it is paired with its neighbour: `max(difference, best with two fewer numbers and one pair fewer)`.

* Time: **O(n · p)** — each prefix and number of pairs.
* Space: **O(p)** — three rows.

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

* [v2-search-the-difference-pair-greedily](../v2-search-the-difference-pair-greedily/README.md): Search the difference, pair greedily (`O(n log n + n log V)` time, `O(1)` space)
