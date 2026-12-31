# 420. Strong Password Checker — v2: Combine the three rules

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/strong-password-checker/)

## Problem

A strong password has 6 to 20 characters, at least one lower-case letter, one upper-case letter and one digit, and no three equal characters in a row. One step inserts, deletes or replaces a character. Return the fewest steps that make `password` strong.

**Example**
```
"a"        → 5
"aA1"      → 3
"1337C0d3" → 0
```

**Constraints**
* `1 <= password.length <= 50`

## Approach: Combine the three rules

> Replacements break runs and add missing kinds at once; use forced deletions where they save the most replacements.

**Three cases.** *Too short:* the answer is `max(6 - n, missing kinds)`; insertions also break runs. *Right length:* a run of length `L` needs `L / 3` replacements, which can supply missing kinds: `max(replacements, missing)`. *Too long:* `n - 20` deletions are forced. Deleting 1 from a run with `L % 3 == 0`, 2 from one with `L % 3 == 1`, and 3 from any other saves one replacement, so use the deletions in this order.

* Time: **O(n)** — one pass and a few loops over the runs.
* Space: **O(n)** — the runs.

## Project layout

| Path | Contents |
|------|----------|
| `src/strong_password.hpp` | Solution |
| `tests/strong_password_test.cpp` | Tests |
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

* [v1-delete-one-by-one-from-a-heap](../v1-delete-one-by-one-from-a-heap/README.md): Delete one by one from a heap (`O(n log n)` time, `O(n)` space)
