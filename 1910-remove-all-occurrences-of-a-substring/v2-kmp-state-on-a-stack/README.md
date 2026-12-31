# 1910. Remove All Occurrences of a Substring — v2: KMP state on a stack

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Stack &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/remove-all-occurrences-of-a-substring/)

## Problem

While `s` contains `part`, remove its leftmost occurrence. Return the result.

**Example**
```
s = "daabcbaabcbc", part = "abc" → "dab"
s = "axxxxyyyyb",   part = "xy"  → "ab"
```

**Constraints**
* `1 <= s.length, part.length <= 1000`

## Approach: KMP state on a stack

> Keep the matched length for every character kept; after a removal, matching continues where it was before.

**Matching that can be undone.** Append characters to a result and store after each one how much of `part` is matched there (as in KMP). When the whole `part` is matched, cut it off; the stored value at the new end tells exactly how much is matched now, so nothing is read twice.

* Time: **O(n + m)** — KMP over the text, plus the failure table.
* Space: **O(n + m)** — result, stored states and table.

## Project layout

| Path | Contents |
|------|----------|
| `src/remove_occurrences.hpp` | Solution |
| `tests/remove_occurrences_test.cpp` | Tests |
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

* [v1-search-and-cut](../v1-search-and-cut/README.md): Search and cut (`O(n² / m)` time, `O(n)` space)
