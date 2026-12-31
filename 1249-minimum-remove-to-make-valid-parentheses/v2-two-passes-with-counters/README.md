# 1249. Minimum Remove to Make Valid Parentheses — v2: Two passes with counters

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Stack &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-remove-to-make-valid-parentheses/)

## Problem

Remove the minimum number of parentheses from `s` (letters stay) so that the result is valid. Return any valid result.

**Example**
```
"lee(t(c)o)de)" → "lee(t(c)o)de"
"a)b(c)d"       → "ab(c)d"
"))(("          → ""
```

**Constraints**
* `1 <= s.length <= 10^5`

## Approach: Two passes with counters

> Drop unpaired closing brackets from the left, and unpaired opening ones from the right.

**The same pass twice.** Going to the right, a closing bracket without an earlier partner is dropped. Going back to the left, the roles are swapped: an opening bracket without a later partner is dropped. The first pass builds the text in reverse order, the second one turns it around again, so one method is enough.

* Time: **O(n)** — two passes.
* Space: **O(n)** — the text.

## Project layout

| Path | Contents |
|------|----------|
| `src/min_remove_to_make_valid.hpp` | Solution |
| `tests/min_remove_to_make_valid_test.cpp` | Tests |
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

* [v1-stack-of-open-indices](../v1-stack-of-open-indices/README.md): Stack of open indices (`O(n)` time, `O(n)` space)
