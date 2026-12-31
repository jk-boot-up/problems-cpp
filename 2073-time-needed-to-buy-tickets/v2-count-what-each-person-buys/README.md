# 2073. Time Needed to Buy Tickets — v2: Count what each person buys

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Queue &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/time-needed-to-buy-tickets/)

## Problem

In each second, the person at the front buys one ticket and goes to the end of the line, or leaves if no more are needed. Return the time until person `k` has bought all tickets.

**Example**
```
tickets = [2,3,2], k = 2   → 6
tickets = [5,1,1,1], k = 0 → 8
```

**Constraints**
* `1 <= n, tickets[i] <= 100`

## Approach: Count what each person buys

> Until person k is finished, everybody buys as many tickets as k, at most what they want.

**Direct formula.** People up to `k` have `tickets[k]` turns before `k` is finished, those behind only `tickets[k] - 1`. Each uses at most as many turns as tickets wanted: add `min(tickets[i], turns)`.

* Time: **O(n)** — one pass.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/ticket_queue.hpp` | Solution |
| `tests/ticket_queue_test.cpp` | Tests |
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

* [v1-simulate-the-queue](../v1-simulate-the-queue/README.md): Simulate the queue (`O(n · t)` time, `O(n)` space)
