# 260. Single Number III — v2: XOR and split by a differing bit

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Bit Manipulation &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/single-number-iii/)

## Problem

In `nums`, exactly two elements appear once and every other element appears exactly twice. Return the two single elements, in any order,
using O(1) extra space.

**Example**
```
[1,2,1,3,2,5] → [3,5]
[-1,0]        → [-1,0]
```

**Constraints**
* `2 <= nums.length <= 3 * 10^4`

## Approach: XOR and split by a differing bit

> XOR of everything is a ^ b; any set bit of it splits the numbers into two groups, one holding each answer.

**Two-group XOR.** XOR-ing everything cancels the pairs and leaves `x = a ^ b`, which is non-zero. Its lowest set bit `x & -x` is a bit
where `a` and `b` differ. XOR the numbers that have that bit into one value and the rest into another: pairs still cancel inside each
group, leaving `a` and `b`.

* Time: **O(n)** — two passes.
* Space: **O(1)**.

## Project layout

| Path | Contents |
|------|----------|
| `src/single_number_iii.hpp` | Solution |
| `tests/single_number_iii_test.cpp` | Tests |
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

* [v1-set-of-open-numbers](../v1-set-of-open-numbers/README.md): Set of open numbers (`O(n)` time, `O(n)` space)
