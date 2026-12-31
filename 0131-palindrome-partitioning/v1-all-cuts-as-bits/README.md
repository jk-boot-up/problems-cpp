# 131. Palindrome Partitioning — v1: All cuts as bits

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Backtracking &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/palindrome-partitioning/)

## Problem

Partition `s` so that every piece is a palindrome. Return all such partitions.

**Example**
```
"aab" → [["a","a","b"],["aa","b"]]
```

**Constraints**
* `1 <= s.length <= 16`; lowercase letters.

## Approach: All cuts as bits

> Each gap is cut or not; test the parts of every combination.

**Brute force.** `n` letters have `n - 1` gaps, so there are 2ⁿ⁻¹ ways to cut. The highest bit stands for the first gap, and a set bit means no cut, so counting down brings short first parts to the front.

* Time: **O(n · 2ⁿ)** — all ways, each tested in linear time.
* Space: **O(n)** — the parts of one way, besides the result.

## Project layout

| Path | Contents |
|------|----------|
| `src/palindrome_partitioning.hpp` | Solution |
| `tests/palindrome_partitioning_test.cpp` | Tests |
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

* [v2-backtracking-over-prefixes](../v2-backtracking-over-prefixes/README.md): Backtracking over prefixes (`O(n · 2ⁿ)` time, `O(n)` space)
