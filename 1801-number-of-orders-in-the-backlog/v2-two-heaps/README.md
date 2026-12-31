# 1801. Number of Orders in the Backlog — v2: Two heaps

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Heap &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/number-of-orders-in-the-backlog/)

## Problem

`orders[i] = [price, amount, type]` stands for `amount` orders, type 0 to buy, type 1 to sell. A buy order is matched with the cheapest sell order in the backlog if that costs at most its price; a sell order with the highest buy order that pays at least its price. Unmatched orders join the backlog. Return their number at the end, modulo `10^9 + 7`.

**Example**
```
[[10,5,0],[15,2,1],[25,1,1],[30,4,0]] → 6
```

**Constraints**
* up to `10^5` entries, prices and amounts up to `10^9`

## Approach: Two heaps

> Buy orders meet the cheapest sell order, sell orders the most expensive buy order.

**Whole batches.** A min-heap holds the sell batches, a max-heap the buy batches. A new batch trades with the top of the other heap as long as prices match; the smaller amount disappears each time. What is left goes into its own heap.

* Time: **O(n log n)** — each trade finishes at least one batch.
* Space: **O(n)** — the heaps.

## Project layout

| Path | Contents |
|------|----------|
| `src/orders_in_backlog.hpp` | Solution |
| `tests/orders_in_backlog_test.cpp` | Tests |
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

* [v1-search-a-list](../v1-search-a-list/README.md): Search a list (`O(n²)` time, `O(n)` space)
