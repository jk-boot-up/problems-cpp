# 1366. Rank Teams by Votes — v2: Sort by vote counts

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Sorting &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/rank-teams-by-votes/)

## Problem

Each vote ranks all teams from best to worst. The team with the most first places wins; ties are broken by second places, and so on; if everything ties, alphabetically. Return the teams in order.

**Example**
```
["ABC","ACB","ABC","ACB","ACB"] → "ACB"
["WXYZ","XYZW"]                 → "XWYZ"
```

**Constraints**
* up to `1000` votes with up to 26 teams

## Approach: Sort by vote counts

> Count for each team how often it was put in each place, and compare teams by these rows.

**One row per team.** `count[t][p]` is how many voters put team `t` in place `p`. A comparator goes through the places and returns the first difference, larger count first; without a difference the letter decides.

* Time: **O(v · n + n² log n)** — counting `v` votes, then sorting `n` teams with rows of length `n`; with at most 26 teams this is linear in the votes.
* Space: **O(n²)** — the counts, at most 26 × 26.

## Project layout

| Path | Contents |
|------|----------|
| `src/rank_teams.hpp` | Solution |
| `tests/rank_teams_test.cpp` | Tests |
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

* [v1-stable-sort-from-the-last-place](../v1-stable-sort-from-the-last-place/README.md): Stable sort from the last place (`O(v · n + n² log n)` time, `O(n²)` space)
