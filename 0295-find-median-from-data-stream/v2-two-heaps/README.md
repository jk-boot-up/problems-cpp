# 295. Find Median from Data Stream — v2: Two heaps

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Heap &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-median-from-data-stream/)

## Problem

Implement `MedianFinder`:
* `addNum(int num)`: add a number from the stream;
* `double findMedian()`: the median of all numbers so far (the mean of the two middle values for an even count).

**Example**
```
addNum(1), addNum(2) → findMedian() = 1.5; addNum(3) → findMedian() = 2.0
```

**Constraints**
* `-10^5 <= num <= 10^5`; up to `5 * 10^4` calls; `findMedian` is called on a non-empty stream.

## Approach: Two heaps

> Keep the smaller half in a max-heap and the larger half in a min-heap; the median sits on their tops.

**Balanced halves.** `low` is a max-heap holding the smaller half; `high` a min-heap holding the larger half, with `low` allowed one
extra element. To add: push into `low`, move `low`'s top to `high` (keeps every value in `low` ≤ every value in `high`), and if `high`
grew bigger than `low`, move its top back.

* Time: **O(log n)** — per add (a few heap operations); findMedian is O(1).
* Space: **O(n)** — both heaps together hold every number.

## Project layout

| Path | Contents |
|------|----------|
| `src/median_finder.hpp` | Solution |
| `tests/median_finder_test.cpp` | Tests |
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

* [v1-sorted-list-with-binary-insertion](../v1-sorted-list-with-binary-insertion/README.md): Sorted list with binary insertion (`O(n)` time, `O(n)` space)
