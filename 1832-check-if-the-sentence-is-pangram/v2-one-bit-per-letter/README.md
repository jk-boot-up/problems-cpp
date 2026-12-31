# 1832. Check if the Sentence Is Pangram — v2: One bit per letter

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Strings &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/check-if-the-sentence-is-pangram/)

## Problem

Return whether `sentence` contains every letter from `a` to `z` at least once.

**Example**
```
"thequickbrownfoxjumpsoverthelazydog" → true
"leetcode"                            → false
```

**Constraints**
* `1 <= sentence.length <= 1000`, lowercase letters

## Approach: One bit per letter

> Set a bit for each letter; in the end, all 26 must be set.

**Bit mask.** Setting a bit twice changes nothing, so an `int` is a perfect set for 26 letters. Compare with `2^26 - 1`.

* Time: **O(n)** — one pass.
* Space: **O(1)** — one number.

## Project layout

| Path | Contents |
|------|----------|
| `src/pangram.hpp` | Solution |
| `tests/pangram_test.cpp` | Tests |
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

* [v1-search-each-letter](../v1-search-each-letter/README.md): Search each letter (`O(26 · n)` time, `O(1)` space)
