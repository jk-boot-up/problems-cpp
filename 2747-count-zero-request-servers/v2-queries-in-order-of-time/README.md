# 2747. Count Zero Request Servers — v2: Queries in order of time

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Sliding Window &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/count-zero-request-servers/)

## Problem

`logs[i] = [server, time]` is a request. For each query time `q`, return how many of the servers `1 … n` received no request from `q - x` to `q` inclusive.

**Example**
```
n = 3, logs = [[1,3],[2,6],[1,5]], x = 5, queries = [10,11]      → [1,2]
n = 3, logs = [[2,4],[2,1],[1,2],[3,1]], x = 2, queries = [3,4]  → [0,1]
```

**Constraints**
* up to `10^5` servers, logs and queries

## Approach: Queries in order of time

> Sort logs and queries; the time window then only moves forward.

**Offline.** The order in which queries are answered is free. With rising times, both borders of the window over the sorted logs only move to the right. A counter per server and the number of servers with a counter above 0 give each answer directly.

* Time: **O(l log l + q log q + n)** — sorting logs and queries.
* Space: **O(n + l + q)** — counters and sorted copies.

## Project layout

| Path | Contents |
|------|----------|
| `src/zero_request_servers.hpp` | Solution |
| `tests/zero_request_servers_test.cpp` | Tests |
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

* [v1-scan-all-logs-per-query](../v1-scan-all-logs-per-query/README.md): Scan all logs per query (`O(q · (l + n))` time, `O(n)` space)
