# 784. Letter Case Permutation — v1: Grow a list

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Backtracking &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/letter-case-permutation/)

## Problem

Each letter of `s` may become lower or upper case. Return all possible strings in any order.

**Example**
```
"a1b2" → ["a1b2","a1B2","A1b2","A1B2"]
"3z4"  → ["3z4","3Z4"]
```

**Constraints**
* `1 <= s.length <= 12`, letters and digits

## Approach: Grow a list

> Extend all strings built so far by the next character.

**Breadth first.** Start with one empty string. A digit is appended to every string; a letter replaces the list by one with both versions of each string.

* Time: **O(n · 2^k)** — copying all strings.
* Space: **O(n · 2^k)** — the whole list exists all the time.

## Project layout

| Path | Contents |
|------|----------|
| `src/letter_case_permutation.hpp` | Solution |
| `tests/letter_case_permutation_test.cpp` | Tests |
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

* [v2-backtracking-over-the-letters](../v2-backtracking-over-the-letters/README.md): Backtracking over the letters (`O(n · 2^k)` time, `O(n)` space)
