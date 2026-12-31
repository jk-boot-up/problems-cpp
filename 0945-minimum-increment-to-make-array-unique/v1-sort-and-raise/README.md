# 945. Minimum Increment to Make Array Unique — v1: Sort and raise

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Counting &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-increment-to-make-array-unique/)

## Problem

One move increases a number by 1. Return the smallest number of moves until all numbers are different.

**Example**
```
[1,2,2]       → 1
[3,2,1,2,1,7] → 6
```

**Constraints**
* `1 <= n <= 10^5`, numbers up to `10^5`

## Approach: Sort and raise

> In sorted order, each number must be at least one more than the number before it.

**Greedy.** `next` is the smallest value that is still free. A smaller number is raised to it. Keeping the order never costs more.

* Time: **O(n log n)** — sorting.
* Space: **O(n)** — the sorted copy.

## Project layout

| Path | Contents |
|------|----------|
| `src/increment_to_unique.hpp` | Solution |
| `tests/increment_to_unique_test.cpp` | Tests |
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

* [v2-push-the-surplus-upwards](../v2-push-the-surplus-upwards/README.md): Push the surplus upwards (`O(n + V)` time, `O(V)` space)
