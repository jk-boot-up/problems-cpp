# 47. Permutations II — v2: Next permutation

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Backtracking &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/permutations-ii/)

## Problem

`nums` may contain duplicates. Return all **unique** permutations, in any order.

**Example**
```
[1,1,2] → [[1,1,2],[1,2,1],[2,1,1]]
```

**Constraints**
* `1 <= nums.length <= 8`

## Approach: Next permutation

> Begin with the sorted order and step to the next larger one.

**No recursion, no marks.** The next permutation raises the last possible place as little as possible and reverses the rest. Equal numbers are handled automatically, because only strictly larger orders follow.

* Time: **O(n · r)** — `r` different orders with a copy each; at most O(n · n!).
* Space: **O(1)** — one array, besides the result.

## Project layout

| Path | Contents |
|------|----------|
| `src/permutations_ii.hpp` | Solution |
| `tests/permutations_ii_test.cpp` | Tests |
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

* [v1-sorted-backtracking-with-used-flags](../v1-sorted-backtracking-with-used-flags/README.md): Sorted backtracking with used flags (`O(n · n!)` time, `O(n)` space)
