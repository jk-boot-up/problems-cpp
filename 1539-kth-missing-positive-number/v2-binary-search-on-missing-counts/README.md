# 1539. Kth Missing Positive Number — v2: Binary search on missing counts

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Binary Search &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/kth-missing-positive-number/)

## Problem

Given a strictly increasing array of positive integers and `k`, return the `k`-th positive integer missing from the array.

**Example**
```
arr = [2,3,4,7,11], k = 5 → 9    (missing: 1,5,6,8,9,…)
arr = [1,2,3,4],    k = 2 → 6
```

**Constraints**
* `1 <= arr.length <= 1000`, `1 <= arr[i], k <= 1000`

## Approach: Binary search on missing counts

> arr[i] − (i + 1) counts the positives missing before arr[i]; binary search where that count reaches k.

**Missing counter.** Before `arr[i]` there are `arr[i] - (i + 1)` missing positives, and this count never decreases. Binary search for the
first index `lo` whose count is at least `k`. Exactly `lo` array values are below the answer, so the answer is `lo + k`.

* Time: **O(log n)** — every step halves the range.
* Space: **O(1)**.

## Project layout

| Path | Contents |
|------|----------|
| `src/kth_missing_positive.hpp` | Solution |
| `tests/kth_missing_positive_test.cpp` | Tests |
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

* [v1-push-the-answer-up](../v1-push-the-answer-up/README.md): Push the answer up (`O(n)` time, `O(1)` space)
