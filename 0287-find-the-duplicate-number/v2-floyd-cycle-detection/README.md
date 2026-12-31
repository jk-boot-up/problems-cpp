# 287. Find the Duplicate Number — v2: Floyd cycle detection

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Two Pointers &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-the-duplicate-number/)

## Problem

`nums` has `n + 1` integers, each in `[1, n]`. Exactly one value is repeated (possibly many times). Return it without modifying the
array and using O(1) extra space.

**Example**
```
[1,3,4,2,2] → 2,   [3,1,3,4,2] → 3,   [3,3,3,3,3] → 3
```

**Constraints**
* `1 <= n <= 10^5`

## Approach: Floyd cycle detection

> Treat i → nums[i] as a linked list; the duplicate is where the cycle begins (Floyd).

**Cycle entrance.** Follow `x → nums[x]` from 0. Two indices point to the duplicate value, so the path forms a cycle whose entrance
is the duplicate. Phase 1: slow (1 step) and fast (2 steps) meet inside the cycle. Phase 2: restart one pointer at 0 and move both one
step at a time; they meet at the entrance.

* Time: **O(n)** — both phases are linear.
* Space: **O(1)** — two indices.

## Project layout

| Path | Contents |
|------|----------|
| `src/find_duplicate.hpp` | Solution |
| `tests/find_duplicate_test.cpp` | Tests |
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

* [v1-seen-set](../v1-seen-set/README.md): Seen set (`O(n)` time, `O(n)` space)
