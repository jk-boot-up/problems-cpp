# 844. Backspace String Compare — v1: Build both results

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Two Pointers &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/backspace-string-compare/)

## Problem

`#` is a backspace. Return `true` if `s` and `t` are equal after typing both into empty editors.

**Example**
```
"ab#c", "ad#c" → true,   "ab##", "c#d#" → true,   "a#c", "b" → false
```

**Constraints**
* `1 <= s.length, t.length <= 200`

**Follow-up:** O(n) time and O(1) space.

## Approach: Build both results

> Type both texts with a stack and compare what is left.

**Simulation.** A letter is appended, and `#` removes the last letter if there is one. The two final texts must be equal.

* Time: **O(m + n)** — each character is handled once.
* Space: **O(m + n)** — both results.

## Project layout

| Path | Contents |
|------|----------|
| `src/backspace_string_compare.hpp` | Solution |
| `tests/backspace_string_compare_test.cpp` | Tests |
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

* [v2-backward-two-pointers](../v2-backward-two-pointers/README.md): Backward two pointers (`O(m + n)` time, `O(1)` space)
