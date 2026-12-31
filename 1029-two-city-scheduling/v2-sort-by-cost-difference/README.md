# 1029. Two City Scheduling — v2: Sort by cost difference

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/two-city-scheduling/)

## Problem

`2n` people are interviewing; `costs[i] = [aCost, bCost]` is the cost of flying person `i` to city A or B. Exactly `n` people must go to
each city. Return the minimum total cost.

**Example**
```
[[10,20],[30,200],[400,50],[30,20]] → 110   (A: 10, 30; B: 50, 20)
```

**Constraints**
* `2 <= costs.length <= 100`, even

## Approach: Sort by cost difference

> Sort people by how much cheaper city A is for them; send the first half to A and the rest to B.

**Relative cost.** Imagine everyone flies to B first; sending person `i` to A instead changes the total by `aCost - bCost`. Choose the `n`
people with the smallest (most negative) changes. Sorting by `aCost - bCost` does exactly that.

* Time: **O(n log n)** — sorting; the sum is linear.
* Space: **O(n)** — the sorted copy.

## Project layout

| Path | Contents |
|------|----------|
| `src/two_city_scheduling.hpp` | Solution |
| `tests/two_city_scheduling_test.cpp` | Tests |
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

* [v1-table-by-people-in-the-first-city](../v1-table-by-people-in-the-first-city/README.md): Table by people in the first city (`O(n²)` time, `O(n)` space)
