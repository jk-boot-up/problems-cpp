# 220. Contains Duplicate III — v2: Ordered window with std::set

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Sliding Window &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/contains-duplicate-iii/)

## Problem

Given `nums`, `indexDiff` and `valueDiff`, return `true` if there are two indices `i != j` with `|i - j| <= indexDiff` and
`|nums[i] - nums[j]| <= valueDiff`.

**Example**
```
nums = [1,2,3,1],     indexDiff = 3, valueDiff = 0 → true
nums = [1,5,9,1,5,9], indexDiff = 2, valueDiff = 3 → false
```

**Constraints**
* `2 <= nums.length <= 10^5`, `-10^9 <= nums[i] <= 10^9`, `1 <= indexDiff <= nums.length`, `0 <= valueDiff <= 10^9`

## Approach: Ordered window with std::set

> Keep the last indexDiff values sorted and ask for the smallest one at least nums[i] − valueDiff.

**Balanced BST window.** Hold the last `indexDiff` values in a `std::set`. For the new value `v`, `lower_bound(v - valueDiff)` is the smallest
candidate that is not too small; if it is also at most `v + valueDiff`, return `true`.

* Time: **O(n log k)** — one ordered lookup, insert and delete per element.
* Space: **O(k)** — the window.

## Project layout

| Path | Contents |
|------|----------|
| `src/contains_duplicate_iii.hpp` | Solution |
| `tests/contains_duplicate_iii_test.cpp` | Tests |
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

* [v1-check-every-nearby-pair](../v1-check-every-nearby-pair/README.md): Check every nearby pair (`O(n · k)` time, `O(1)` space)
* [v3-buckets-over-a-sliding-window](../v3-buckets-over-a-sliding-window/README.md): Buckets over a sliding window (`O(n)` time, `O(min(n, k))` space)
