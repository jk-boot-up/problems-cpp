# 649. Dota2 Senate — v1: Strike out the next opponent

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Queue &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/dota2-senate/)

## Problem

Senators from parties `R` and `D` act in order, round after round. Each active senator bans one opponent from all future rounds. When only
one party has active senators, it wins. Return `"Radiant"` or `"Dire"`.

**Example**
```
"RD" → "Radiant",   "RDD" → "Dire"
```

**Constraints**
* `1 <= n <= 10^4`

## Approach: Strike out the next opponent

> Go around the circle and remove the next active opponent each time.

**Direct simulation.** Each active senator bans the opponent who would act next, because this one is the most dangerous. If no opponent is found, the own party has won.

* Time: **O(n²)** — a search around the circle for each ban.
* Space: **O(n)** — the marks.

## Project layout

| Path | Contents |
|------|----------|
| `src/dota2_senate.hpp` | Solution |
| `tests/dota2_senate_test.cpp` | Tests |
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

* [v2-two-queues-by-turn-order](../v2-two-queues-by-turn-order/README.md): Two queues by turn order (`O(n)` time, `O(n)` space)
