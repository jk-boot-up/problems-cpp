# 1456. Maximum Number of Vowels in a Substring of Given Length — v2: Fixed sliding window

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Sliding Window &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-number-of-vowels-in-a-substring-of-given-length/)

## Problem

Return the maximum number of vowels in any substring of `s` with length `k`.

**Example**
```
s = "abciiidef", k = 3 → 3,   s = "aeiou", k = 2 → 2,   s = "leetcode", k = 3 → 2
```

**Constraints**
* `1 <= k <= s.length <= 10^5`

## Approach: Fixed sliding window

> Slide a window of size k, counting vowels that enter and leave.

**Rolling count.** Add 1 when a vowel enters the window, subtract 1 when one leaves; track the maximum.

* Time: **O(n)** — one pass.
* Space: **O(1)** — a counter.

## Project layout

| Path | Contents |
|------|----------|
| `src/max_vowels.hpp` | Solution |
| `tests/max_vowels_test.cpp` | Tests |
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

* [v1-count-each-part-again](../v1-count-each-part-again/README.md): Count each part again (`O(n · k)` time, `O(1)` space)
