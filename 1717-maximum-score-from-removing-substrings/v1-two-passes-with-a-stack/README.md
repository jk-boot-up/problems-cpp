# 1717. Maximum Score From Removing Substrings — v1: Two passes with a stack

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Stack &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-score-from-removing-substrings/)

## Problem

Removing a substring `"ab"` gives `x` points, removing `"ba"` gives `y` points. Repeat as often as possible. Return the largest total.

**Example**
```
"cdbcbbaaabab", x = 4, y = 5   → 19
"aabbaaxybbaabb", x = 5, y = 4 → 20
```

**Constraints**
* `1 <= s.length <= 10^5`, `1 <= x, y <= 10^4`

## Approach: Two passes with a stack

> First remove all expensive pairs with a stack, then all cheap ones from the result.

**Like matching brackets.** The stack holds the letters that are left. If the top and the new letter form the pair, pop. The second pass works on what the first one left.

* Time: **O(n)** — two passes.
* Space: **O(n)** — the remaining letters.

## Project layout

| Path | Contents |
|------|----------|
| `src/maximum_gain.hpp` | Solution |
| `tests/maximum_gain_test.cpp` | Tests |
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

* [v2-two-counters](../v2-two-counters/README.md): Two counters (`O(n)` time, `O(1)` space)
