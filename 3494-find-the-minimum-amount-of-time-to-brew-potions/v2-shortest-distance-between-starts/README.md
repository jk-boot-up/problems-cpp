# 3494. Find the Minimum Amount of Time to Brew Potions — v2: Shortest distance between starts

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Prefix Sum &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-the-minimum-amount-of-time-to-brew-potions/)

## Problem

Wizard `i` needs `skill[i] * mana[j]` for potion `j`. Every potion goes through all wizards in order without waiting anywhere, and the potions are brewed in order. Return the smallest total time.

**Example**
```
skill = [1,5,2,4], mana = [5,1,4,2] → 110
skill = [1,1,1], mana = [1,1,1]     → 5
skill = [1,2,3,4], mana = [1,2]     → 21
```

**Constraints**
* `1 <= n, m <= 5000`, values up to `5000`

## Approach: Shortest distance between starts

> A potion may start as soon as it never catches up with the one before it.

**Compare two neighbouring potions.** Let `before(i)` be the sum of the skills before wizard `i`. If potion `j` starts `d` after potion `j - 1`, then wizard `i` is free in time if `d + before(i) · mana[j] >= before(i + 1) · mana[j-1]`. The largest of these differences is the smallest valid `d`. The total is the sum of all `d` plus the duration of the last potion.

* Time: **O(n · m)** — all wizards for each potion.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/brew_potions.hpp` | Solution |
| `tests/brew_potions_test.cpp` | Tests |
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

* [v1-finish-time-of-every-wizard](../v1-finish-time-of-every-wizard/README.md): Finish time of every wizard (`O(n · m)` time, `O(n)` space)
