# 2024. Maximize the Confusion of an Exam — v2: A window with few changes

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Sliding Window &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximize-the-confusion-of-an-exam/)

## Problem

`answerKey` consists of `T` and `F`. Change at most `k` answers and return the greatest possible number of equal answers in a row.

**Example**
```
"TTFF", k = 2     → 4
"TFFT", k = 1     → 3
"TTFTTFTT", k = 1 → 5
```

**Constraints**
* `1 <= k <= n <= 5 * 10^4`

## Approach: A window with few changes

> A window works if the rarer letter occurs at most k times.

**Change the minority.** In a window, all answers become equal if the rarer letter is changed. While `min(#T, #F) > k`, move the left border. Checking both letters at once makes one pass sufficient.

* Time: **O(n)** — both borders only move to the right.
* Space: **O(1)** — two counters.

## Project layout

| Path | Contents |
|------|----------|
| `src/exam_confusion.hpp` | Solution |
| `tests/exam_confusion_test.cpp` | Tests |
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

* [v1-extend-from-each-start](../v1-extend-from-each-start/README.md): Extend from each start (`O(n²)` time, `O(1)` space)
