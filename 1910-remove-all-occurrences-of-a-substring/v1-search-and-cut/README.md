# 1910. Remove All Occurrences of a Substring — v1: Search and cut

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Stack &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/remove-all-occurrences-of-a-substring/)

## Problem

While `s` contains `part`, remove its leftmost occurrence. Return the result.

**Example**
```
s = "daabcbaabcbc", part = "abc" → "dab"
s = "axxxxyyyyb",   part = "xy"  → "ab"
```

**Constraints**
* `1 <= s.length, part.length <= 1000`

## Approach: Search and cut

> Find the leftmost occurrence again and again and delete it.

**Follow the description.** `indexOf` finds the leftmost occurrence, `delete` removes it. Stop when none is left.

* Time: **O(n² / m)** — up to n / m removals, each with a search and a shift; in the worst case the search compares O(n · m) characters.
* Space: **O(n)** — the changing string.

## Project layout

| Path | Contents |
|------|----------|
| `src/remove_occurrences.hpp` | Solution |
| `tests/remove_occurrences_test.cpp` | Tests |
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

* [v2-kmp-state-on-a-stack](../v2-kmp-state-on-a-stack/README.md): KMP state on a stack (`O(n + m)` time, `O(n + m)` space)
