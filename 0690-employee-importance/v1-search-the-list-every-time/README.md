# 690. Employee Importance — v1: Search the list every time

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Graph BFS &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/employee-importance/)

## Problem

Every employee has an `id`, an `importance` and the ids of the direct subordinates. Return the total importance of the employee `id` and all direct and indirect subordinates.

**Example**
```
[[1,5,[2,3]],[2,3,[]],[3,3,[]]], id = 1 → 11
[[1,2,[5]],[5,-3,[]]], id = 5           → -3
```

**Constraints**
* up to `2000` employees; the ids are unique

## Approach: Search the list every time

> Look for each employee in the list and recurse.

**Without a map.** Short, but each lookup may read the whole list.

* Time: **O(n²)** — a search per employee.
* Space: **O(n)** — recursion depth, if everybody leads one other.

## Project layout

| Path | Contents |
|------|----------|
| `src/employee_importance.hpp` | Solution |
| `tests/employee_importance_test.cpp` | Tests |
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

* [v2-map-and-queue](../v2-map-and-queue/README.md): Map and queue (`O(n)` time, `O(n)` space)
