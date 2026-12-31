# 1209. Remove All Adjacent Duplicates in String II — v1: Search the next group again and again

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Stack &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/remove-all-adjacent-duplicates-in-string-ii/)

## Problem

Repeatedly remove `k` adjacent equal letters from `s` until no such group remains. Return the final string.

**Example**
```
s = "abcd",                 k = 2 → "abcd"
s = "deeedbbcccbdaa",       k = 3 → "aa"
s = "pbbcggttciiippooaais", k = 2 → "ps"
```

**Constraints**
* `1 <= s.length <= 10^5`, `2 <= k <= 10^4`

## Approach: Search the next group again and again

> Find k equal neighbours, delete them, and begin from the front.

**Simulation.** After each deletion, new groups can arise at the joint, so the search starts again.

* Time: **O(n² / k)** — up to `n / k` deletions with one pass each.
* Space: **O(n)** — the text.

## Project layout

| Path | Contents |
|------|----------|
| `src/remove_adjacent_duplicates_ii.hpp` | Solution |
| `tests/remove_adjacent_duplicates_ii_test.cpp` | Tests |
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

* [v2-stack-of-runs](../v2-stack-of-runs/README.md): Stack of runs (`O(n)` time, `O(n)` space)
