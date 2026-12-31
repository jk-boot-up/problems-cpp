# 1834. Single-Threaded CPU — v2: Sort by arrival, heap by duration

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Heap &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/single-threaded-cpu/)

## Problem

`tasks[i] = [enqueueTime, processingTime]`. An idle CPU takes the available task with the shortest processing time (lowest index on ties) and finishes it without a break. Return the processing order.

**Example**
```
[[1,2],[2,4],[3,2],[4,1]]          → [0,2,3,1]
[[7,10],[7,12],[7,5],[7,4],[7,2]]  → [4,3,2,0,1]
```

**Constraints**
* `1 <= n <= 10^5`, times up to `10^9`

## Approach: Sort by arrival, heap by duration

> Tasks enter a heap when they arrive; the CPU always takes the shortest one.

**Two orders.** Sort the indices by arrival. At the current time, move all arrived tasks into a heap ordered by duration and index. If the heap is empty, jump to the next arrival. Otherwise run the top task and advance the time (as `long long`).

* Time: **O(n log n)** — sorting and heap operations.
* Space: **O(n)** — order and heap.

## Project layout

| Path | Contents |
|------|----------|
| `src/single_threaded_cpu.hpp` | Solution |
| `tests/single_threaded_cpu_test.cpp` | Tests |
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

* [v1-scan-all-tasks-each-time](../v1-scan-all-tasks-each-time/README.md): Scan all tasks each time (`O(n²)` time, `O(n)` space)
