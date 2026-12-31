# 283. Move Zeroes — v2: Swap with write pointer

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Two Pointers &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/move-zeroes/)

## Problem

Move all `0`s in `nums` to the end **in place**, keeping the relative order of the non-zero values.

**Example**
```
[0,1,0,3,12] → [1,3,12,0,0]
```

**Constraints**
* `1 <= nums.length <= 10^4`

## Approach: Swap with write pointer

> Swap each non-zero value forward to the write pointer; zeros drift to the back.

**Read/write pointers.** `k` is where the next non-zero belongs. For each non-zero `nums[i]`, swap it with `nums[k]` and advance `k`.

* Time: **O(n)** — one pass.
* Space: **O(1)** — in place.

## Project layout

| Path | Contents |
|------|----------|
| `src/move_zeroes.hpp` | Solution |
| `tests/move_zeroes_test.cpp` | Tests |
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

* [v1-copy-to-a-second-array](../v1-copy-to-a-second-array/README.md): Copy to a second array (`O(n)` time, `O(n)` space)
