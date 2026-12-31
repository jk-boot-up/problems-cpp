# 520. Detect Capital — v1: Compare with the second letter

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** String &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/detect-capital/)

## Problem

The use of capitals is right if all letters are capitals (`USA`), none is (`leetcode`), or only the first one (`Google`). Return whether `word` is written correctly.

**Example**
```
"USA"  → true
"FlaG" → false
```

**Constraints**
* `1 <= word.length <= 100`

## Approach: Compare with the second letter

> All letters after the first one must have the same case.

**Stop early.** If the first letter is small, the rest must be small too. Otherwise, all others must have the same case as the second letter. The first contradiction ends the search.

* Time: **O(n)** — at most one pass.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/detect_capital.hpp` | Solution |
| `tests/detect_capital_test.cpp` | Tests |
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

* [v2-count-the-capitals](../v2-count-the-capitals/README.md): Count the capitals (`O(n)` time, `O(1)` space)
