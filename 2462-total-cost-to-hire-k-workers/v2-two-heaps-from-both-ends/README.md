# 2462. Total Cost to Hire K Workers — v2: Two heaps from both ends

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Heap &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/total-cost-to-hire-k-workers/)

## Problem

Hire exactly `k` workers in `k` sessions. In each session, choose the cheapest worker among the first `candidates` and the last `candidates`
remaining workers (ties go to the smaller index). Return the total cost.

**Example**
```
costs = [17,12,10,2,7,2,11,20,8], k = 3, candidates = 4 → 11
costs = [1,2,4,1], k = 3, candidates = 3               → 4
```

**Constraints**
* `1 <= k, candidates <= costs.length <= 10^5`

## Approach: Two heaps from both ends

> Two min-heaps hold the first and last `candidates` workers; each round hire the cheaper top and refill that side.

**Two heaps + two pointers.** Fill `left` with the first `candidates` and `right` with the last (without overlap). Each session, take the
smaller top (left on ties, since it has the smaller index) and refill that heap from its pointer if workers remain between the pointers.

* Time: **O((k + candidates) log candidates)** — heap operations.
* Space: **O(candidates)** — the two heaps.

## Project layout

| Path | Contents |
|------|----------|
| `src/total_cost_to_hire.hpp` | Solution |
| `tests/total_cost_to_hire_test.cpp` | Tests |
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

* [v1-search-the-candidates-each-time](../v1-search-the-candidates-each-time/README.md): Search the candidates each time (`O(k · n)` time, `O(n)` space)
