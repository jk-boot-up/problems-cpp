# 1653. Minimum Deletions to Make String Balanced — v2: Prefix and suffix counts

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** String &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-deletions-to-make-string-balanced/)

## Problem

A string of `a` and `b` is balanced if no `b` stands before an `a`. Return the fewest deletions that make `s` balanced.

**Example**
```
"aababbab" → 2
"bbaaaaabb" → 2
```

**Constraints**
* `1 <= s.length <= 10^5`

## Approach: Prefix and suffix counts

> Precompute the number of a after each border; count the b before it on the way.

**Remember the counts.** The array `after` holds how many `a` stand at or after each index. Walking the border to the right, the cost is `b` before plus `after[k]`.

* Time: **O(n)** — two passes.
* Space: **O(n)** — the suffix counts.

## Project layout

| Path | Contents |
|------|----------|
| `src/min_deletions_balanced.hpp` | Solution |
| `tests/min_deletions_balanced_test.cpp` | Tests |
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

* [v1-try-every-border](../v1-try-every-border/README.md): Try every border (`O(n²)` time, `O(1)` space)
* [v3-delete-this-a-or-all-b-before-it](../v3-delete-this-a-or-all-b-before-it/README.md): Delete this a, or all b before it (`O(n)` time, `O(1)` space)
