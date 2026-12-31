# 1408. String Matching in an Array — v1: Compare all pairs

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Trie &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/string-matching-in-an-array/)

## Problem

Return all strings in `words` that are a substring of another word, in any order. All words are different.

**Example**
```
["mass","as","hero","superhero"] → ["as","hero"]
["leetcode","et","code"]         → ["et","code"]
["blue","green","bu"]            → []
```

**Constraints**
* up to `100` words with up to `30` letters

## Approach: Compare all pairs

> Test for each word whether another one contains it.

**Brute force.** Stop at the first word that contains it.

* Time: **O(n² · L²)** — all pairs with a simple substring search.
* Space: **O(1)** — besides the result.

## Project layout

| Path | Contents |
|------|----------|
| `src/words_in_words.hpp` | Solution |
| `tests/words_in_words_test.cpp` | Tests |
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

* [v2-trie-of-all-suffixes](../v2-trie-of-all-suffixes/README.md): Trie of all suffixes (`O(n · L²)` time, `O(n · L²)` space)
