# 1604. Alert Using Same Key-Card Three or More Times in a One Hour Period — v1: Sort all records together

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Sorting &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/alert-using-same-key-card-three-or-more-times-in-a-one-hour-period/)

## Problem

`keyName[i]` used the key-card at `keyTime[i]` (`"HH:MM"`, all on one day). Return the names, in alphabetical order, of everybody who used it at least three times within one hour (60 minutes included).

**Example**
```
daniel 10:00, 10:40, 11:00; luis 09:00, 11:00, 13:00, 15:00 → ["daniel"]
alice 12:01, 12:00, 18:00; bob 21:00, 21:20, 21:30, 23:00   → ["bob"]
```

**Constraints**
* up to `10^5` uses

## Approach: Sort all records together

> Text like "name time" sorts by name first and then by time.

**One big list.** `"HH:MM"` sorts correctly as text. After sorting, compare each record with the one two places before: same name and at most 60 minutes. A name is added only once.

* Time: **O(n log n)** — sorting the records.
* Space: **O(n)** — the records.

## Project layout

| Path | Contents |
|------|----------|
| `src/key_card_alert.hpp` | Solution |
| `tests/key_card_alert_test.cpp` | Tests |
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

* [v2-sort-the-times-of-each-person](../v2-sort-the-times-of-each-person/README.md): Sort the times of each person (`O(n log n)` time, `O(n)` space)
