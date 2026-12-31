# 1882. Process Tasks Using Servers — v1: Look at all servers

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Heap &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/process-tasks-using-servers/)

## Problem

Task `j` arrives at second `j` and takes `tasks[j]` seconds. The first waiting task goes to the free server with the smallest weight (then the smallest index); if none is free, it waits. Return the server for each task.

**Example**
```
servers = [3,3,2], tasks = [1,2,3,2,1,2]       → [2,2,0,2,1,2]
servers = [5,1,4,3,2], tasks = [2,1,2,4,5,2,1] → [1,4,1,4,1,3,2]
```

**Constraints**
* up to `2 * 10^5` servers and tasks

## Approach: Look at all servers

> Store when each server becomes free and scan them for every task.

**One array.** Among the servers that are free at the current time, take the lightest. If there is none, move the time to the earliest finish and scan again.

* Time: **O(n · m)** — all servers for each task.
* Space: **O(n)** — one time per server.

## Project layout

| Path | Contents |
|------|----------|
| `src/process_tasks.hpp` | Solution |
| `tests/process_tasks_test.cpp` | Tests |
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

* [v2-two-heaps](../v2-two-heaps/README.md): Two heaps (`O((n + m) log n)` time, `O(n)` space)
