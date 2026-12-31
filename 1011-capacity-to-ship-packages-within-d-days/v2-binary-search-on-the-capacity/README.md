# 1011. Capacity To Ship Packages Within D Days — v2: Binary search on the capacity

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Binary Search &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/capacity-to-ship-packages-within-d-days/)

## Problem

Packages with the given `weights` are loaded in order onto a ship that sails once a day. Return the smallest ship capacity that delivers all of
them within `days` days.

**Example**
```
weights = [1,2,3,4,5,6,7,8,9,10], days = 5 → 15
weights = [3,2,2,4,1,4],          days = 3 → 6
weights = [1,2,3,1,1],            days = 4 → 3
```

**Constraints**
* `1 <= days <= weights.length <= 5 * 10^4`, `1 <= weights[i] <= 500`

## Approach: Binary search on the capacity

> If a capacity works, every larger one works too, so binary search for the smallest that ships everything in time.

**Search the answer.** The capacity must be at least the heaviest package and never needs to exceed the total weight. For a guess, load greedily:
start a new day whenever the next package does not fit. If that takes at most `days` days, try smaller; otherwise try larger.

* Time: **O(n log S)** — `S` is the total weight; one pass per guess.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/ship_within_days.hpp` | Solution |
| `tests/ship_within_days_test.cpp` | Tests |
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

* [v1-try-every-capacity](../v1-try-every-capacity/README.md): Try every capacity (`O(n · S)` time, `O(1)` space)
