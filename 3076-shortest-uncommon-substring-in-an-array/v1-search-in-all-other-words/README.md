# 3076. Shortest Uncommon Substring in an Array — v1: Search in all other words

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Hash Map &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/shortest-uncommon-substring-in-an-array/)

## Problem

For each string of `arr`, return its shortest substring that occurs in no other string of the array. For equal lengths, take the lexicographically smallest one; if there is none, return `""`.

**Example**
```
["cab","ad","bad","c"] → ["ab","","ba",""]
["abc","bcd","abcd"]   → ["","","abcd"]
```

**Constraints**
* up to `100` strings with up to `20` letters

## Approach: Search in all other words

> Test each substring directly against every other word.

**Brute force.** Go through the lengths in ascending order and ask all other words with `contains`.

* Time: **O(n² · L⁴)** — `L²` substrings per word, each searched in `n` words in up to `L²` steps.
* Space: **O(L)** — one substring at a time.

## Project layout

| Path | Contents |
|------|----------|
| `src/uncommon_substring.hpp` | Solution |
| `tests/uncommon_substring_test.cpp` | Tests |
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

* [v2-count-the-words-per-substring](../v2-count-the-words-per-substring/README.md): Count the words per substring (`O(n · L³)` time, `O(n · L³)` space)
