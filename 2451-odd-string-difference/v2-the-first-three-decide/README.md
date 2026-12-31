# 2451. Odd String Difference — v2: The first three decide

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Strings &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/odd-string-difference/)

## Problem

All words have equal length. The differences between neighbouring letters are the same for all words except one. Return this word.

**Example**
```
["adc","wzy","abc"]       → "abc"
["aaa","bob","ccc","ddd"] → "bob"
```

**Constraints**
* `3 <= words.length <= 100`, words of `2` to `20` letters

## Approach: The first three decide

> Among three words, at least two share the common pattern.

**Compare with the first word.** Two words have the same differences if the distance between their letters is the same at every index. If the first two agree, the odd one comes later: find it. If not, one of these two is odd, and the third word tells which.

* Time: **O(n · m)** — each word is compared once; `m` is the word length.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/odd_string.hpp` | Solution |
| `tests/odd_string_test.cpp` | Tests |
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

* [v1-group-by-differences](../v1-group-by-differences/README.md): Group by differences (`O(n · m)` time, `O(m)` space)
