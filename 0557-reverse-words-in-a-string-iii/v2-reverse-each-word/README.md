# 557. Reverse Words in a String III — v2: Reverse each word

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Two Pointers &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/reverse-words-in-a-string-iii/)

## Problem

Reverse the characters of every word in `s` while keeping the word order and the single spaces.

**Example**
```
"Let's take LeetCode contest" → "s'teL ekat edoCteeL tsetnoc"
```

**Constraints**
* `1 <= s.length <= 5 * 10^4`; words are separated by single spaces.

## Approach: Reverse each word

> Find each word's boundaries and reverse its characters in place.

**Two pointers per word.** Scan for each word's start and end, and swap characters inward.

* Time: **O(n)** — each character is swapped once.
* Space: **O(n)** — the character array.

## Project layout

| Path | Contents |
|------|----------|
| `src/reverse_words_iii.hpp` | Solution |
| `tests/reverse_words_iii_test.cpp` | Tests |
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

* [v1-split-and-join](../v1-split-and-join/README.md): Split and join (`O(n)` time, `O(n)` space)
