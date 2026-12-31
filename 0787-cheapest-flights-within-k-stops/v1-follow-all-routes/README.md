# 787. Cheapest Flights Within K Stops — v1: Follow all routes

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Graph General &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/cheapest-flights-within-k-stops/)

## Problem

`flights[i] = [from, to, price]`. Return the cheapest price from `src` to `dst` using at most `k` stops (k + 1 flights), or `-1`.

**Example**
```
n = 4, flights = [[0,1,100],[1,2,100],[2,0,100],[1,3,600],[2,3,200]], src = 0, dst = 3, k = 1 → 700
n = 3, flights = [[0,1,100],[1,2,100],[0,2,500]], src = 0, dst = 2, k = 0 → 500
```

**Constraints**
* `1 <= n <= 100`; `0 <= k < n`

## Approach: Follow all routes

> Continue each flight until the stops are used up.

**Depth-first search.** From a city, try every departing flight with one stop less. At most `k + 1` flights are allowed, so circles end by themselves. The same city with the same rest of stops may be visited many times.

* Time: **O(E · d^k)** — `d` is the largest number of flights from one city; each call scans all `E` flights.
* Space: **O(k)** — recursion depth.

## Project layout

| Path | Contents |
|------|----------|
| `src/cheapest_flights.hpp` | Solution |
| `tests/cheapest_flights_test.cpp` | Tests |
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

* [v2-bellman-ford-with-k-1-rounds](../v2-bellman-ford-with-k-1-rounds/README.md): Bellman–Ford with k + 1 rounds (`O(k · E)` time, `O(n)` space)
