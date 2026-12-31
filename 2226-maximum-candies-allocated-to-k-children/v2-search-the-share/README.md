# 2226. Maximum Candies Allocated to K Children — v2: Search the share

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Binary Search &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-candies-allocated-to-k-children/)

## Problem

Piles of candies may be divided but not merged. Give each of `k` children the same number of candies, each from a single pile. Return the largest possible number per child.

**Example**
```
[5,8,6], k = 3 → 5
[2,5], k = 11  → 0
```

**Constraints**
* `1 <= candies.length <= 10^5`, `1 <= k <= 10^12`

## Approach: Search the share

> A share of s feeds the sum of pile / s children; find the largest share that feeds k.

**Binary search on the answer.** The larger the share, the fewer children can be fed. Search between 0 (always possible) and the largest pile. The number of children needs `long long`.

* Time: **O(n log V)** — `V` is the largest pile.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/maximum_candies.hpp` | Solution |
| `tests/maximum_candies_test.cpp` | Tests |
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

* [v1-try-every-share](../v1-try-every-share/README.md): Try every share (`O(n · V)` time, `O(1)` space)
