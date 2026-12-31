# 916. Word Subsets — v1: Test every pair

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Counting &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/word-subsets/)

## Problem

`b` is a subset of `a` if every letter occurs in `a` at least as often as in `b`. Return all words of `words1` for which every word of `words2` is a subset.

**Example**
```
["amazon","apple","facebook","google","leetcode"], ["e","o"]   → ["facebook","google","leetcode"]
["amazon","apple","facebook","google","leetcode"], ["lc","eo"] → ["leetcode"]
```

**Constraints**
* up to `10^4` words with up to `10` letters each

## Approach: Test every pair

> Compare each word with each requirement separately.

**Brute force.** The counters of `a` are computed once, those of `b` for each pair.

* Time: **O(n · m · 26)** — all pairs of words.
* Space: **O(1)** — 26 counters each.

## Project layout

| Path | Contents |
|------|----------|
| `src/universal_words.hpp` | Solution |
| `tests/universal_words_test.cpp` | Tests |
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

* [v2-combine-all-requirements](../v2-combine-all-requirements/README.md): Combine all requirements (`O(L)` time, `O(1)` space)
