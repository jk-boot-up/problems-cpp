# 2942. Find Words Containing Character — v1: A set of letters per word

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Strings &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-words-containing-character/)

## Problem

Return the indices of all words that contain the letter `x`, in any order.

**Example**
```
["leet","code"], "e"            → [0,1]
["abc","bcd","aaaa","cbc"], "a" → [0,2]
["abc","bcd","aaaa","cbc"], "z" → []
```

**Constraints**
* up to `50` words with up to `50` letters

## Approach: A set of letters per word

> Turn each word into a number with one bit per letter, then test a single bit.

**Bitmask.** Bit 0 stands for `a`, bit 25 for `z`. Once the masks exist, each further question about another letter would take only one operation per word.

* Time: **O(L)** — every letter is read once.
* Space: **O(1)** — one number per word at a time.

## Project layout

| Path | Contents |
|------|----------|
| `src/words_containing.hpp` | Solution |
| `tests/words_containing_test.cpp` | Tests |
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

* [v2-search-each-word](../v2-search-each-word/README.md): Search each word (`O(L)` time, `O(1)` space)
