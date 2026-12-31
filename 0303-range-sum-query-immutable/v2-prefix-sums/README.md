# 303. Range Sum Query - Immutable — v2: Prefix sums

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Prefix Sum &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/range-sum-query-immutable/)

## Problem

Implement `NumArray`:

* `NumArray(vector<int> nums)`
* `int sumRange(int left, int right)` — the sum of `nums[left..right]` inclusive.

**Example**
```
nums = [-2,0,3,-5,2,-1]
sumRange(0,2) → 1, sumRange(2,5) → -1, sumRange(0,5) → -3
```

**Constraints**
* `1 <= nums.length <= 10^4`, up to `10^4` queries

## Approach: Prefix sums

> Precompute prefix sums once; any range sum is the difference of two prefixes.

**Prefix sums.** Store `prefix[i] = nums[0] + … + nums[i-1]` with `prefix[0] = 0`. Then
`sumRange(l, r) = prefix[r + 1] - prefix[l]`.

* Time: **O(1)** — per query, after O(n) setup.
* Space: **O(n)** — the prefix array.

## Project layout

| Path | Contents |
|------|----------|
| `src/num_array.hpp` | Solution |
| `tests/num_array_test.cpp` | Tests |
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

* [v1-add-for-each-question](../v1-add-for-each-question/README.md): Add for each question (`O(n)` time, `O(1)` space)
