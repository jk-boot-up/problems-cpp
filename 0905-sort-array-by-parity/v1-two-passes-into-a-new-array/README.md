# 905. Sort Array By Parity — v1: Two passes into a new array

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Two Pointers &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/sort-array-by-parity/)

## Problem

Move all even numbers of `nums` to the front, followed by all odd ones. Any order inside the two parts is accepted.

**Example**
```
[3,1,2,4] → [2,4,1,3] (or another valid order)
```

**Constraints**
* `1 <= nums.length <= 5000`

## Approach: Two passes into a new array

> Copy the even numbers first, then the odd ones.

**Stable copy.** Both parts keep their original order, at the cost of a second array.

* Time: **O(n)** — two passes.
* Space: **O(n)** — the new array.

## Project layout

| Path | Contents |
|------|----------|
| `src/sort_array_by_parity.hpp` | Solution |
| `tests/sort_array_by_parity_test.cpp` | Tests |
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

* [v2-swap-even-numbers-forward](../v2-swap-even-numbers-forward/README.md): Swap even numbers forward (`O(n)` time, `O(1)` space)
