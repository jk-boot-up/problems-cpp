# 526. Beautiful Arrangement — v2: Bit mask DP

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Backtracking &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/beautiful-arrangement/)

## Problem

Count the permutations of `1 … n` in which for every position `i` (from 1) either `perm[i]` is divisible by `i` or `i` is divisible by `perm[i]`.

**Example**
```
n = 2 → 2
n = 1 → 1
```

**Constraints**
* `1 <= n <= 15`

## Approach: Bit mask DP

> Which numbers are used tells how many positions are filled, so the set alone is the state.

**Sets as numbers.** `ways[set]` is the number of ways to fill the first `|set|` positions with exactly these numbers. The next position is `|set| + 1`; add every unused number that fits there. Going through the sets in increasing order handles all smaller sets first.

* Time: **O(n · 2^n)** — each set with each number.
* Space: **O(2^n)** — one value per set.

## Project layout

| Path | Contents |
|------|----------|
| `src/beautiful_arrangement.hpp` | Solution |
| `tests/beautiful_arrangement_test.cpp` | Tests |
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

* [v1-backtracking-from-the-back](../v1-backtracking-from-the-back/README.md): Backtracking from the back (`O(k)` time, `O(n)` space)
