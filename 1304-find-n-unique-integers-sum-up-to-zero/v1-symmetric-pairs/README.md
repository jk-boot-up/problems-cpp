# 1304. Find N Unique Integers Sum up to Zero — v1: Symmetric pairs

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-n-unique-integers-sum-up-to-zero/)

## Problem

Return any array of `n` **distinct** integers that add up to 0.

**Example**
```
n = 5 → [-2,-1,0,1,2]   (any valid answer is accepted)
n = 1 → [0]
```

**Constraints**
* `1 <= n <= 1000`

## Approach: Symmetric pairs

> Pair each k with −k; add a 0 when n is odd.

**Mirror pairs.** Put `k` and `-k` for `k = 1..n/2`; each pair cancels. If `n` is odd, the remaining slot holds `0`.

* Time: **O(n)** — one step per pair.
* Space: **O(1)** — besides the output.

## Project layout

| Path | Contents |
|------|----------|
| `src/sum_zero.hpp` | Solution |
| `tests/sum_zero_test.cpp` | Tests |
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

* [v2-balance-with-the-last-number](../v2-balance-with-the-last-number/README.md): Balance with the last number (`O(n)` time, `O(1)` space)
