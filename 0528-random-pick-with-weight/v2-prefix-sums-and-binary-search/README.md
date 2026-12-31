# 528. Random Pick with Weight — v2: Prefix sums and binary search

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Randomized &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/random-pick-with-weight/)

## Problem

Given positive weights `w`, implement `pickIndex()` so that index `i` is returned with probability `w[i] / sum(w)`.

**Example**
```
w = [1]    → always 0
w = [1,3]  → 0 about 25% of the time, 1 about 75%
```

**Constraints**
* `1 <= w.length <= 10^4`, `1 <= w[i] <= 10^5`, up to `10^4` picks

## Approach: Prefix sums and binary search

> Lay the weights end to end on a line, throw a random dart, and binary search for the segment it hits.

**Darts on a number line.** With prefix sums, index `i` owns the numbers from `prefix[i-1] + 1` to `prefix[i]`, exactly `w[i]` of them. Draw a
uniform number in `1..total` and find the first prefix that is at least that number with binary search.

* Time: **O(log n)** — per pick, after an O(n) setup.
* Space: **O(n)** — the prefix sums.

## Project layout

| Path | Contents |
|------|----------|
| `src/random_pick_with_weight.hpp` | Solution |
| `tests/random_pick_with_weight_test.cpp` | Tests |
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

* [v1-subtract-weights-one-by-one](../v1-subtract-weights-one-by-one/README.md): Subtract weights one by one (`O(n)` time, `O(1)` space)
