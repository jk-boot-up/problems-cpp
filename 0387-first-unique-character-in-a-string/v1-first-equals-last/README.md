# 387. First Unique Character in a String — v1: First equals last

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Arrays & Hashing &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/first-unique-character-in-a-string/)

## Problem

Return the index of the first character of `s` that does not repeat, or `-1`.

**Example**
```
"leetcode" → 0,   "loveleetcode" → 2,   "aabb" → -1
```

**Constraints**
* `1 <= s.length <= 10^5`; lowercase letters.

## Approach: First equals last

> A letter is unique if its first and its last position are the same.

**Library search.** For each index, ask for the first and the last occurrence of its letter. No counters are needed, but each question may read the whole string.

* Time: **O(n²)** — up to `n` steps per letter.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/first_unique_character.hpp` | Solution |
| `tests/first_unique_character_test.cpp` | Tests |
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

* [v2-counting-array](../v2-counting-array/README.md): Counting array (`O(n)` time, `O(1)` space)
