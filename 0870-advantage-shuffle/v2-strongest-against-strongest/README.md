# 870. Advantage Shuffle — v2: Strongest against strongest

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/advantage-shuffle/)

## Problem

Rearrange `nums1` so that as many indices as possible have `nums1[i] > nums2[i]`. Return any best arrangement.

**Example**
```
[2,7,11,15], [1,10,4,11]   → [2,11,7,15]
[12,24,8,32], [13,25,32,11] → [24,32,8,12]
```

**Constraints**
* `1 <= n <= 10^5`

## Approach: Strongest against strongest

> Serve the largest opponents first: beat them with the largest number, or sacrifice the smallest.

**Two pointers on the sorted numbers.** If our largest number beats the largest opponent, use it there. If it does not, nobody can beat this opponent, so give the smallest number away. Sort the indices of `nums2` to know where each number belongs.

* Time: **O(n log n)** — sorting.
* Space: **O(n)** — sorted copy and indices.

## Project layout

| Path | Contents |
|------|----------|
| `src/advantage_shuffle.hpp` | Solution |
| `tests/advantage_shuffle_test.cpp` | Tests |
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

* [v1-smallest-winner-from-a-sorted-multiset](../v1-smallest-winner-from-a-sorted-multiset/README.md): Smallest winner from a sorted multiset (`O(n log n)` time, `O(n)` space)
