# 2303. Calculate Amount Paid in Taxes — v1: Changes of the rate

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Simulation &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/calculate-amount-paid-in-taxes/)

## Problem

`brackets[i] = [upper, percent]`, sorted by upper limit: the income above the previous limit and up to `upper` is taxed with `percent`. Return the tax for `income`.

**Example**
```
[[3,50],[7,10],[12,25]], income = 10 → 2.65   (1.5 + 0.4 + 0.75)
[[1,0],[4,25],[5,50]], income = 2    → 0.25
```

**Constraints**
* up to `100` brackets, `income <= 1000`

## Approach: Changes of the rate

> At each limit, only the difference between the new and the old rate is added for everything above it.

**Another view.** Tax the whole income with the first rate. At each limit, the income above it is taxed with the difference to the next rate, which may be negative. The sum is the same.

* Time: **O(b)** — `b` brackets.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/calculate_tax.hpp` | Solution |
| `tests/calculate_tax_test.cpp` | Tests |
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

* [v2-bracket-by-bracket](../v2-bracket-by-bracket/README.md): Bracket by bracket (`O(b)` time, `O(1)` space)
