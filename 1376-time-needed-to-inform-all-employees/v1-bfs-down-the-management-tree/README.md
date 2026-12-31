# 1376. Time Needed to Inform All Employees — v1: BFS down the management tree

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Tree &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/time-needed-to-inform-all-employees/)

## Problem

A company has `n` employees; `manager[i]` is the direct manager of `i` (`-1` for the head, `headID`). Starting with the head, each manager
needs `informTime[i]` minutes to tell all direct reports, who then pass it on. Return the minutes until everyone knows.

**Example**
```
n = 6, headID = 2, manager = [2,2,-1,2,2,2], informTime = [0,0,1,0,0,0] → 1
n = 7, headID = 6, manager = [1,2,3,4,5,6,-1], informTime = [0,6,5,4,3,2,1] → 21
```

**Constraints**
* `1 <= n <= 10^5`

## Approach: BFS down the management tree

> The company is a tree rooted at the head; the answer is the slowest root-to-leaf chain of inform times.

**Tree paths.** Build child lists from `manager` (as linked arrays, so no per-node lists). Traverse from the head with a queue, carrying the
time at which each employee hears the news: a child hears at `time[parent] + informTime[parent]`. The answer is the latest time. Iteration
avoids deep recursion on a 10⁵-long chain.

* Time: **O(n)** — every employee enters the queue once.
* Space: **O(n)** — the lists of direct reports and the queue.

## Project layout

| Path | Contents |
|------|----------|
| `src/time_to_inform.hpp` | Solution |
| `tests/time_to_inform_test.cpp` | Tests |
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

* [v2-climb-up-to-the-head](../v2-climb-up-to-the-head/README.md): Climb up to the head (`O(n)` time, `O(1)` space)
