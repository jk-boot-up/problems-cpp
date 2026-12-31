# 401. Binary Watch — v2: Test every time

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Bit Manipulation &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/binary-watch/)

## Problem

A binary watch shows the hour (0–11) with 4 lamps and the minute (0–59) with 6 lamps. Return all times with exactly `turnedOn` lamps on, in any order. The hour has no leading zero, the minute always two digits.

**Example**
```
turnedOn = 1 → ["0:01","0:02","0:04","0:08","0:16","0:32","1:00","2:00","4:00","8:00"]
turnedOn = 9 → []
```

**Constraints**
* `0 <= turnedOn <= 10`

## Approach: Test every time

> There are only 720 times; count the bits of hour and minute for each one.

**Turn the question around.** Instead of choosing lamps and checking whether they show a valid time, go through all valid times and count their lamps with `std::popcount`.

* Time: **O(1)** — always 720 times.
* Space: **O(1)** — besides the result.

## Project layout

| Path | Contents |
|------|----------|
| `src/binary_watch.hpp` | Solution |
| `tests/binary_watch_test.cpp` | Tests |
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

* [v1-choose-the-lamps](../v1-choose-the-lamps/README.md): Choose the lamps (`O(1)` time, `O(1)` space)
