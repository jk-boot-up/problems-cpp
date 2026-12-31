# 857. Minimum Cost to Hire K Workers — v2: Sort by wage ratio, heap of qualities

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-cost-to-hire-k-workers/)

## Problem

Hire exactly `k` workers. Everyone must be paid in proportion to their quality within the group and at least the own minimum wage. Return the smallest total cost.

**Example**
```
quality = [10,20,5], wage = [70,50,30], k = 2       → 105.0
quality = [3,1,10,10,1], wage = [4,8,2,2,7], k = 3  → 30.66667
```

**Constraints**
* `1 <= k <= n <= 10^4`

## Approach: Sort by wage ratio, heap of qualities

> The worker with the highest wage per quality sets the rate; keep the k smallest qualities below it.

**One rate for the group.** The rate per unit of quality is the largest `wage / quality` in the group. Sort by this ratio. With worker `i` as the maximum, choose the `k` smallest qualities among those up to `i`: a max-heap drops the largest one. The cost is the sum of qualities times the ratio.

* Time: **O(n log n)** — sorting and heap operations.
* Space: **O(n)** — order and heap.

## Project layout

| Path | Contents |
|------|----------|
| `src/min_cost_to_hire_workers.hpp` | Solution |
| `tests/min_cost_to_hire_workers_test.cpp` | Tests |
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

* [v1-try-every-worker-as-the-rate](../v1-try-every-worker-as-the-rate/README.md): Try every worker as the rate (`O(n² log n)` time, `O(n)` space)
