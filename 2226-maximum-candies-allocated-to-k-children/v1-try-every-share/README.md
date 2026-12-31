# 2226. Maximum Candies Allocated to K Children — v1: Try every share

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

## Approach: Try every share

> Lower the share by one until enough children can be fed.

**Linear search.** Start with the largest pile and go down. The first share that is enough is the answer.

* Time: **O(n · V)** — `V` is the largest pile.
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

* [v2-search-the-share](../v2-search-the-share/README.md): Search the share (`O(n log V)` time, `O(1)` space)
