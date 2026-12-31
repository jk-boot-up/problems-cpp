# 2380. Time Needed to Rearrange a Binary String — v2: Arrival time of each one

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Dynamic Programming &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/time-needed-to-rearrange-a-binary-string/)

## Problem

In one second, every occurrence of `"01"` is replaced by `"10"` at the same time. Return after how many seconds no `"01"` is left.

**Example**
```
"0110101" → 4
"11100"   → 0
```

**Constraints**
* `1 <= s.length <= 1000`

## Approach: Arrival time of each one

> Each 1 must pass all zeros before it, and it may be held up by the 1 in front.

**The last 1 decides.** A 1 with `z` zeros before it needs at least `z` steps. It must also arrive at least one second after the 1 before it, since they cannot move through each other. So `time = max(time + 1, z)` for each 1 that has zeros before it.

* Time: **O(n)** — one pass.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/rearrange_binary_string.hpp` | Solution |
| `tests/rearrange_binary_string_test.cpp` | Tests |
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

* [v1-replace-second-by-second](../v1-replace-second-by-second/README.md): Replace second by second (`O(n²)` time, `O(n)` space)
