# 821. Shortest Distance to a Character — v2: Two passes

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Two Pointers &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/shortest-distance-to-a-character/)

## Problem

For each index of `s`, return the distance to the closest occurrence of the character `c`, which occurs at least once.

**Example**
```
"loveleetcode", 'e' → [3,2,1,0,1,0,0,1,2,2,1,0]
"aaab", 'b'         → [3,2,1,0]
```

**Constraints**
* `1 <= s.length <= 10^4`

## Approach: Two passes

> The closest occurrence is either the last one on the left or the next one on the right.

**Left to right, then back.** The first pass stores the distance to the last occurrence seen. The second pass does the same from the right and keeps the smaller value.

* Time: **O(n)** — two passes.
* Space: **O(1)** — besides the result.

## Project layout

| Path | Contents |
|------|----------|
| `src/distance_to_character.hpp` | Solution |
| `tests/distance_to_character_test.cpp` | Tests |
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

* [v1-search-from-each-index](../v1-search-from-each-index/README.md): Search from each index (`O(n²)` time, `O(1)` space)
