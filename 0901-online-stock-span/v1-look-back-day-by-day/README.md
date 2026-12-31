# 901. Online Stock Span — v1: Look back day by day

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Stack &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/online-stock-span/)

## Problem

Implement `StockSpanner.next(price)`: return today's **span**, the number of consecutive days (ending today, going backward) with a price
at most today's price.

**Example**
```
next(100)=1, next(80)=1, next(60)=1, next(70)=2, next(60)=1, next(75)=4, next(85)=6
```

**Constraints**
* At most `10^4` calls.

## Approach: Look back day by day

> Store all prices and count backwards for each new one.

**Direct translation.** Go back as long as the prices are not higher. Rising prices make every call walk through all days.

* Time: **O(n)** — for one call of `next` after `n` days, O(n²) for all.
* Space: **O(n)** — all prices.

## Project layout

| Path | Contents |
|------|----------|
| `src/stock_spanner.hpp` | Solution |
| `tests/stock_spanner_test.cpp` | Tests |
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

* [v2-monotonic-stack-with-spans](../v2-monotonic-stack-with-spans/README.md): Monotonic stack with spans (`O(1)` time, `O(n)` space)
