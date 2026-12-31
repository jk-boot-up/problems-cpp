# 935. Knight Dialer — v1: Memoized recursion

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Dynamic Programming &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/knight-dialer/)

## Problem

A chess knight stands on a digit of a phone pad (rows `123`, `456`, `789`, `*0#`) and makes `n - 1` jumps, always landing on digits. Return how many different numbers of length `n` it can dial, modulo `10^9 + 7`.

**Example**
```
n = 1    → 10
n = 2    → 20
n = 3131 → 136006598
```

**Constraints**
* `1 <= n <= 5000`

## Approach: Memoized recursion

> Ask how many numbers can still be dialled from a digit with a given number of jumps left.

**Recursion with a memo.** The count for a digit and `k` remaining jumps is the sum over all next digits with `k - 1` jumps. Without a memo the same questions come up again and again, about 2.3^n times; with it, each of the 10 · n questions is answered once.

* Time: **O(n)** — ten digits for each number of jumps.
* Space: **O(n)** — the memo and the recursion depth.

## Project layout

| Path | Contents |
|------|----------|
| `src/knight_dialer.hpp` | Solution |
| `tests/knight_dialer_test.cpp` | Tests |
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

* [v2-count-per-digit-step-by-step](../v2-count-per-digit-step-by-step/README.md): Count per digit, step by step (`O(n)` time, `O(1)` space)
