# 1614. Maximum Nesting Depth of the Parentheses — v1: Remove inner pairs in rounds

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** String &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-nesting-depth-of-the-parentheses/)

## Problem

Return the largest number of nested parentheses in the valid expression `s`, which may also contain digits and `+ - * /`.

**Example**
```
"(1+(2*3)+((8)/4))+1" → 3
"()(())((()()))"      → 3
```

**Constraints**
* `1 <= s.length <= 100`

## Approach: Remove inner pairs in rounds

> Keep only brackets and delete all "()" again and again; the number of rounds is the depth.

**Peeling.** Each round removes the innermost pairs. Deleting `()` once can make new pairs, but these belong to the next round.

* Time: **O(n²)** — up to n/2 rounds over the string.
* Space: **O(n)** — the string.

## Project layout

| Path | Contents |
|------|----------|
| `src/max_nesting_depth.hpp` | Solution |
| `src/string_utils.hpp` | Small string functions such as `split` and `join` |
| `tests/max_nesting_depth_test.cpp` | Tests |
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

* [v2-count-open-brackets](../v2-count-open-brackets/README.md): Count open brackets (`O(n)` time, `O(1)` space)
