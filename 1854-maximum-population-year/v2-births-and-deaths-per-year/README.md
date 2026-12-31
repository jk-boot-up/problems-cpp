# 1854. Maximum Population Year — v2: Births and deaths per year

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Prefix Sum &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-population-year/)

## Problem

`logs[i] = [birth, death]`; a person counts from the year of birth up to the year before death. Return the earliest year with the largest population.

**Example**
```
[[1993,1999],[2000,2010]]             → 1993
[[1950,1961],[1960,1971],[1970,1981]] → 1960
```

**Constraints**
* `1 <= logs.length <= 100`, years 1950 to 2050

## Approach: Births and deaths per year

> Record +1 for a birth and -1 for a death and add up over the years.

**Difference array.** The population changes only in years with a birth or a death. The prefix sum over 101 years gives the population of each; a strict comparison keeps the earliest maximum.

* Time: **O(n)** — plus 101 years.
* Space: **O(1)** — 101 counters.

## Project layout

| Path | Contents |
|------|----------|
| `src/maximum_population_year.hpp` | Solution |
| `tests/maximum_population_year_test.cpp` | Tests |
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

* [v1-count-for-each-birth-year](../v1-count-for-each-birth-year/README.md): Count for each birth year (`O(n²)` time, `O(1)` space)
