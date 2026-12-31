# 1160. Find Words That Can Be Formed by Characters — v2: Compare letter counts

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Counting &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-words-that-can-be-formed-by-characters/)

## Problem

A word is good if it can be written with the letters of `chars`, using each at most once per word. Return the sum of the lengths of all good words.

**Example**
```
["cat","bt","hat","tree"], "atach"                → 6
["hello","world","leetcode"], "welldonehoneyr"    → 10
```

**Constraints**
* up to `1000` words with up to `100` letters

## Approach: Compare letter counts

> A word is good if no letter occurs more often in it than in chars.

**Counting.** Count the letters of `chars` once. For each word, count its letters and stop as soon as one count is larger than the supply.

* Time: **O(n)** — `n` is the total number of letters.
* Space: **O(1)** — 26 counters each.

## Project layout

| Path | Contents |
|------|----------|
| `src/words_from_characters.hpp` | Solution |
| `tests/words_from_characters_test.cpp` | Tests |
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

* [v1-cross-out-letters](../v1-cross-out-letters/README.md): Cross out letters (`O(n · m)` time, `O(m)` space)
