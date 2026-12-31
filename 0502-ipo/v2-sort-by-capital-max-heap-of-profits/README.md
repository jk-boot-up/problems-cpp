# 502. IPO — v2: Sort by capital + max-heap of profits

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Heap &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/ipo/)

## Problem

You have initial capital `w` and may finish at most `k` distinct projects. Project `i` needs at least `capital[i]` to start and adds
`profits[i]` to your capital when finished. Return the maximum capital after at most `k` projects.

**Example**
```
Input:  k = 2, w = 0, profits = [1,2,3], capital = [0,1,1]
Output: 4   (do project 0 → w = 1, then project 2 → w = 4)
```

**Constraints**
* `1 <= k <= 10^5`; `0 <= w <= 10^9`; `1 <= n <= 10^5`

## Approach: Sort by capital + max-heap of profits

> Unlock every project you can afford, then always take the most profitable unlocked one.

**Greedy with two structures.** Sort projects by required capital. Repeat `k` times: push the profits of every project whose capital
requirement is now within `w` into a max-heap; if the heap is empty, stop; otherwise add the largest profit to `w`.

* Time: **O(n log n)** — sorting plus heap operations (k ≤ n relevant pops).
* Space: **O(n)** — the sorted index and the heap.

## Project layout

| Path | Contents |
|------|----------|
| `src/ipo.hpp` | Solution |
| `tests/ipo_test.cpp` | Tests |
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

* [v1-search-the-best-project-each-time](../v1-search-the-best-project-each-time/README.md): Search the best project each time (`O(n · k)` time, `O(n)` space)
