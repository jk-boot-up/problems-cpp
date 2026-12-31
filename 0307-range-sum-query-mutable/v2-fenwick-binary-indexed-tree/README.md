# 307. Range Sum Query - Mutable — v2: Fenwick (binary indexed) tree

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Fenwick Tree &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/range-sum-query-mutable/)

## Problem

Implement `NumArray` supporting both updates and range sums:

* `NumArray(vector<int> nums)`
* `void update(int index, int val)` — set `nums[index] = val`.
* `int sumRange(int left, int right)` — the sum of `nums[left..right]`.

**Example**
```
nums = [1,3,5]
sumRange(0,2) → 9, update(1,2), sumRange(0,2) → 8
```

**Constraints**
* `1 <= nums.length <= 3 * 10^4`, up to `3 * 10^4` calls

## Approach: Fenwick (binary indexed) tree

> A Fenwick tree stores partial sums over power-of-two blocks, so both update and prefix sum take log n steps.

**Fenwick tree.** Slot `i` (1-based) stores the sum of the `i & -i` elements ending at `i`. A prefix sum walks `i -= i & -i`, collecting
at most `log n` slots; an update by `delta` walks `i += i & -i`, touching every slot that covers that index. A range sum is the difference
of two prefix sums. Keep a copy of the values to turn `update` into a delta.

* Time: **O(log n)** — per update or query.
* Space: **O(n)** — the tree.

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

* [v1-plain-array-sum-on-demand](../v1-plain-array-sum-on-demand/README.md): Plain array, sum on demand (`O(n)` time, `O(n)` space)
