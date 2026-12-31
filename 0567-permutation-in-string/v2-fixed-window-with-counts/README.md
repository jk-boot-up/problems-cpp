# 567. Permutation in String — v2: Fixed window with counts

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Sliding Window &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/permutation-in-string/)

## Problem

Return `true` if `s2` contains a permutation of `s1` as a substring.

**Example**
```
s1 = "ab", s2 = "eidbaooo" → true ("ba"),   s1 = "ab", s2 = "eidboaoo" → false
```

**Constraints**
* `1 <= s1.length, s2.length <= 10^4`; lowercase letters.

## Approach: Fixed window with counts

> Slide a window of length |s1| over s2; a permutation exists when the window's letter counts equal s1's.

**Counts + matches.** Keep `need[26]` (s1 minus window) and `zero` = how many letters currently have `need == 0`. Each letter entering or
leaving the window updates one count and `zero` in O(1); `zero == 26` means the window is a permutation.

* Time: **O(n)** — n = |s2|.
* Space: **O(1)** — 26 counters.

## Project layout

| Path | Contents |
|------|----------|
| `src/permutation_in_string.hpp` | Solution |
| `tests/permutation_in_string_test.cpp` | Tests |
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

* [v1-remove-found-letters](../v1-remove-found-letters/README.md): Remove found letters (`O(n · m²)` time, `O(m)` space)
