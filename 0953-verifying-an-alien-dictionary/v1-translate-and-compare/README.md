# 953. Verifying an Alien Dictionary — v1: Translate and compare

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Strings &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/verifying-an-alien-dictionary/)

## Problem

Return whether `words` are sorted according to the alphabet `order`. A word that is the beginning of another one comes first.

**Example**
```
["hello","leetcode"], "hlabcdefgijkmnopqrstuvwxyz"   → true
["word","world","row"], "worldabcefghijkmnpqstuvxyz" → false
["apple","app"], normal alphabet                     → false
```

**Constraints**
* up to `100` words with up to `20` letters

## Approach: Translate and compare

> Replace each letter by the normal letter of the same rank; then ordinary string comparison works.

**Reuse the normal order.** After the translation, the operator `>` of `std::string` gives the alien order, including the rule for beginnings.

* Time: **O(n)** — translating and comparing all letters.
* Space: **O(n)** — the translated words.

## Project layout

| Path | Contents |
|------|----------|
| `src/alien_dictionary.hpp` | Solution |
| `tests/alien_dictionary_test.cpp` | Tests |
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

* [v2-compare-neighbours-by-rank](../v2-compare-neighbours-by-rank/README.md): Compare neighbours by rank (`O(n)` time, `O(1)` space)
