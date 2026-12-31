# 2390. Removing Stars From a String — v2: Read from the end

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Stack &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/removing-stars-from-a-string/)

## Problem

Each `*` in `s` removes itself and the closest non-star character to its left. Return the string after all stars are processed (the input
always allows this).

**Example**
```
"leet**cod*e" → "lecoe",   "erase*****" → ""
```

**Constraints**
* `1 <= s.length <= 10^5`

## Approach: Read from the end

> Count the stars and skip as many letters.

**Backwards.** Seen from the right, a star comes before the letter it removes. So each letter knows immediately whether it stays, and no written letter has to be deleted.

* Time: **O(n)** — one pass; reversing takes the same.
* Space: **O(n)** — the result.

## Project layout

| Path | Contents |
|------|----------|
| `src/removing_stars.hpp` | Solution |
| `tests/removing_stars_test.cpp` | Tests |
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

* [v1-stack-via-string](../v1-stack-via-string/README.md): Stack via string (`O(n)` time, `O(n)` space)
