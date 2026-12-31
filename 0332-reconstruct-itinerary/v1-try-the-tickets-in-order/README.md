# 332. Reconstruct Itinerary — v1: Try the tickets in order

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Graph General &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/reconstruct-itinerary/)

## Problem

Given airline `tickets[i] = [from, to]`, use **all** tickets exactly once to build an itinerary starting at `"JFK"`. If several are valid,
return the lexicographically smallest. At least one valid itinerary exists.

**Example**
```
[["MUC","LHR"],["JFK","MUC"],["SFO","SJC"],["LHR","SFO"]] → ["JFK","MUC","LHR","SFO","SJC"]
[["JFK","SFO"],["JFK","ATL"],["SFO","ATL"],["ATL","JFK"],["ATL","SFO"]] → ["JFK","ATL","JFK","SFO","ATL","SFO"]
```

**Constraints**
* `1 <= tickets.length <= 300`

## Approach: Try the tickets in order

> Always take the smallest unused destination and go back when stuck.

**Backtracking.** Sort the tickets by destination. From the current airport, try every unused ticket in this order. The first way that uses all tickets is the smallest one. In a dead end, give the last ticket back.

* Time: **O(d^E)** — `d` is the largest number of tickets from one airport; in the worst case, all ways are tried.
* Space: **O(E)** — sorted tickets, marks and the way.

## Project layout

| Path | Contents |
|------|----------|
| `src/reconstruct_itinerary.hpp` | Solution |
| `tests/reconstruct_itinerary_test.cpp` | Tests |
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

* [v2-hierholzer-with-sorted-destinations](../v2-hierholzer-with-sorted-destinations/README.md): Hierholzer with sorted destinations (`O(E log E)` time, `O(E)` space)
