# 3186. Maximum Total Damage With Spell Casting — v1: Sorted map with a search

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** 1D DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-total-damage-with-spell-casting/)

## Problem

If a spell with damage `d` is cast, no spell with damage `d - 2`, `d - 1`, `d + 1` or `d + 2` may be cast; equal ones are allowed. Return the largest total damage.

**Example**
```
[1,1,3,4] → 6   (1 + 1 + 4)
[7,1,6,6] → 13  (1 + 6 + 6)
```

**Constraints**
* `1 <= power.length <= 10^5`, `1 <= power[i] <= 10^9`

## Approach: Sorted map with a search

> Keep the best result for each value in a sorted map and search the last allowed one.

**Sorted map.** A `std::map` counts the copies. A second one stores the best total up to each value; the entry in front of `upper_bound(d - 3)` is the last value that does not conflict.

* Time: **O(n log n)** — tree operations.
* Space: **O(n)** — two maps.

## Project layout

| Path | Contents |
|------|----------|
| `src/maximum_spell_damage.hpp` | Solution |
| `tests/maximum_spell_damage_test.cpp` | Tests |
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

* [v2-sorted-values-with-a-second-pointer](../v2-sorted-values-with-a-second-pointer/README.md): Sorted values with a second pointer (`O(n log n)` time, `O(n)` space)
