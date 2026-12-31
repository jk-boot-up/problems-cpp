# 2241. Design an ATM Machine — v2: Divide by each note

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Design &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/design-an-atm-machine/)

## Problem

A machine holds notes of 20, 50, 100, 200 and 500 dollars. `deposit(banknotesCount)` adds notes in this order. `withdraw(amount)` always prefers larger notes and returns the number of notes of each kind, or `[-1]` if this does not work out; then no notes are taken.

**Example**
```
deposit([0,0,1,2,1]), withdraw(600) → [0,0,1,0,1]
deposit([0,1,0,1,1]), withdraw(600) → [-1]
withdraw(550) → [0,1,0,0,1]
```

**Constraints**
* up to `5000` calls, counts and amounts up to `10^9`

## Approach: Divide by each note

> From the largest note down, take as many as needed and available.

**Prescribed greedy.** For each note, take `min(available, amount / value)`. The machine must not try another combination: 600 with notes of 500 and three of 200 is rejected, because the 500 is taken first. Reduce the stock only after success. The counters are `long long`, since many deposits may add up.

* Time: **O(1)** — five notes per call.
* Space: **O(1)** — five counters.

## Project layout

| Path | Contents |
|------|----------|
| `src/atm.hpp` | Solution |
| `tests/atm_test.cpp` | Tests |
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

* [v1-one-note-after-the-other](../v1-one-note-after-the-other/README.md): One note after the other (`O(A / 20)` time, `O(1)` space)
