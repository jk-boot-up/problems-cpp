# 696. Count Binary Substrings — v2: Compare neighbouring runs

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Strings &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/count-binary-substrings/)

## Problem

Count the substrings of a binary string `s` that have equally many 0s and 1s with all 0s together and all 1s together. Repeated substrings count each time.

**Example**
```
"00110011" → 6   (0011, 01, 1100, 10, 0011, 01)
"10101"    → 4
```

**Constraints**
* `1 <= s.length <= 10^5`

## Approach: Compare neighbouring runs

> Two neighbouring runs of lengths a and b contain exactly min(a, b) valid substrings.

**Runs.** A valid substring sits across one border between runs, taking the same number of characters from each side, from 1 up to the shorter run. So add
`min(previous run, current run)` at every border. Only the last two run lengths are needed.

* Time: **O(n)** — one pass.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/count_binary_substrings.hpp` | Solution |
| `tests/count_binary_substrings_test.cpp` | Tests |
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

* [v1-expand-around-every-border](../v1-expand-around-every-border/README.md): Expand around every border (`O(n)` time, `O(1)` space)
