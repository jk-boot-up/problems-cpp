# 819. Most Common Word — v1: Compare all words

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Hashmap &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/most-common-word/)

## Problem

Return the most frequent word of `paragraph` that is not in `banned`, in lower case. Upper and lower case do not matter, and punctuation separates words. The answer is unique.

**Example**
```
"Bob hit a ball, the hit BALL flew far after it was hit.", banned = ["hit"] → "ball"
"a.", banned = []                                                           → "a"
```

**Constraints**
* `1 <= paragraph.length <= 1000`; symbols are `!?',;.` and space

## Approach: Compare all words

> Split the text and count each word with a loop over all words.

**No map.** For every word that is not banned, count equal words in the list and keep the best.

* Time: **O(w² · l)** — `w` words of length `l`, all pairs compared.
* Space: **O(n)** — the list of words.

## Project layout

| Path | Contents |
|------|----------|
| `src/most_common_word.hpp` | Solution |
| `tests/most_common_word_test.cpp` | Tests |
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

* [v2-count-while-reading](../v2-count-while-reading/README.md): Count while reading (`O(n + b)` time, `O(n + b)` space)
