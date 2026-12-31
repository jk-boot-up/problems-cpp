# 2276. Count Integers in Intervals — v2: Sorted map of separate intervals

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Design &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/count-integers-in-intervals/)

## Problem

`add(left, right)` adds the interval `[left, right]` to a set of intervals. `count()` returns how many whole numbers lie in at least one interval.

**Example**
```
add(2,3), add(7,10), count() → 6
add(5,8), count() → 8
```

**Constraints**
* numbers up to `10^9`, up to `10^5` calls

## Approach: Sorted map of separate intervals

> Keep the intervals disjoint; a new one swallows all that it touches.

**Merge on insertion.** A `std::map` stores each interval as `left → right`. The entry in front of `upper_bound(right)` is the last interval that begins at or before the new end. As long as it overlaps, remove it, subtract its size and extend the new interval. Each interval is removed at most once, so the work is spread over all calls.

* Time: **O(log n)** — amortised for `add`; `count` takes O(1).
* Space: **O(n)** — the intervals.

## Project layout

| Path | Contents |
|------|----------|
| `src/count_intervals.hpp` | Solution |
| `tests/count_intervals_test.cpp` | Tests |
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

* [v1-list-of-intervals](../v1-list-of-intervals/README.md): List of intervals (`O(n)` time, `O(n)` space)
