# 3208. Alternating Groups II — v2: Length of the alternating run

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Sliding Window &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/alternating-groups-ii/)

## Problem

`colors` is a circle of red (0) and blue (1) tiles. Count the groups of `k` neighbouring tiles whose colours alternate.

**Example**
```
[0,1,0,1,0], k = 3     → 3
[0,1,0,0,1,0,1], k = 6 → 2
[1,1,0,1], k = 4       → 0
```

**Constraints**
* `3 <= k <= colors.length <= 10^5`

## Approach: Length of the alternating run

> Walk around the circle and count each position where the current run has at least k tiles.

**One run counter.** Go `k - 1` tiles beyond the end, so that groups across the border are complete. If a tile differs from the one before, the run grows, otherwise it restarts at 1. Whenever it is at least `k`, one group ends here.

* Time: **O(n + k)** — one pass around the circle and a bit more.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/alternating_groups.hpp` | Solution |
| `tests/alternating_groups_test.cpp` | Tests |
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

* [v1-check-every-group](../v1-check-every-group/README.md): Check every group (`O(n · k)` time, `O(1)` space)
