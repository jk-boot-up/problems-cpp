# 2366. Minimum Replacements to Sort the Array — v1: Search the number of parts

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-replacements-to-sort-the-array/)

## Problem

One operation replaces an element by two positive numbers with the same sum. Return the fewest operations after which `nums` is sorted in non-decreasing order.

**Example**
```
[3,9,3]     → 2   (9 becomes 3 + 3 + 3)
[1,2,3,4,5] → 0
```

**Constraints**
* `1 <= nums.length <= 10^5`, `1 <= nums[i] <= 10^9`

## Approach: Search the number of parts

> Raise the number of parts by one until the largest part fits.

**Step by step.** Start with one part and add another as long as the largest one, `⌈x / parts⌉`, is above the limit. Easy to see, but slow for a large number before a small one.

* Time: **O(n · V)** — up to `V` parts per element, `V` being the largest value.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/minimum_replacements.hpp` | Solution |
| `tests/minimum_replacements_test.cpp` | Tests |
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

* [v2-from-the-right-split-evenly](../v2-from-the-right-split-evenly/README.md): From the right, split evenly (`O(n)` time, `O(1)` space)
