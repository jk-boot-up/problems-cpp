# 962. Maximum Width Ramp — v2: Sort the indices by value

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Monotonic Stack &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-width-ramp/)

## Problem

A ramp is a pair `i < j` with `nums[i] <= nums[j]`; its width is `j - i`. Return the largest width, or 0.

**Example**
```
[6,0,8,2,1,5]         → 4   (0 at 1, 5 at 5)
[9,8,1,0,1,9,4,0,4,1] → 7
```

**Constraints**
* `2 <= nums.length <= 5 * 10^4`

## Approach: Sort the indices by value

> In order of value, each index pairs with the smallest index seen before.

**Order by value.** After a stable sort by value, every earlier index has a value that is not larger. The best partner for `j` is the smallest index so far.

* Time: **O(n log n)** — sorting.
* Space: **O(n)** — the indices.

## Project layout

| Path | Contents |
|------|----------|
| `src/maximum_width_ramp.hpp` | Solution |
| `tests/maximum_width_ramp_test.cpp` | Tests |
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

* [v1-check-all-pairs](../v1-check-all-pairs/README.md): Check all pairs (`O(n²)` time, `O(1)` space)
* [v3-stack-of-possible-starts](../v3-stack-of-possible-starts/README.md): Stack of possible starts (`O(n)` time, `O(n)` space)
