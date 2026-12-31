# 846. Hand of Straights — v1: Take the smallest card from a heap

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/hand-of-straights/)

## Problem

Can the cards in `hand` be rearranged into groups of `groupSize` **consecutive** values?

**Example**
```
hand = [1,2,3,6,2,3,4,7,8], groupSize = 3 → true ([1,2,3],[2,3,4],[6,7,8])
hand = [1,2,3,4,5], groupSize = 4          → false
```

**Constraints**
* `1 <= hand.length <= 10^4`; `1 <= groupSize <= hand.length`

## Approach: Take the smallest card from a heap

> Begin a group with the smallest card and take the following ones out.

**Direct simulation.** The smallest remaining card must begin a group, so the rest of the group is fixed. The heap finds the minimum quickly, but removing a certain card needs a search through the heap.

* Time: **O(n²)** — a linear search for each removed card.
* Space: **O(n)** — the heap.

## Project layout

| Path | Contents |
|------|----------|
| `src/hand_of_straights.hpp` | Solution |
| `tests/hand_of_straights_test.cpp` | Tests |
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

* [v2-sort-counts](../v2-sort-counts/README.md): Sort + counts (`O(n log n)` time, `O(n)` space)
