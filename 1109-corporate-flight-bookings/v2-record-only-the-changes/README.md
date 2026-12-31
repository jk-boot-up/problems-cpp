# 1109. Corporate Flight Bookings — v2: Record only the changes

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Prefix Sum &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/corporate-flight-bookings/)

## Problem

`bookings[i] = [first, last, seats]` reserves `seats` seats on each of the flights `first` to `last`. Return the total for each of the `n` flights.

**Example**
```
[[1,2,10],[2,3,20],[2,5,25]], n = 5 → [10,55,45,25,25]
[[1,2,10],[2,2,15]], n = 2          → [10,25]
```

**Constraints**
* up to `2 * 10^4` flights and bookings

## Approach: Record only the changes

> A booking changes the number of seats at its first flight and after its last.

**Difference array.** Add `seats` at `first` and subtract them at `last + 1`. The prefix sums then give the total of each flight.

* Time: **O(n + b)** — two entries per booking, one pass over the flights.
* Space: **O(1)** — besides the result.

## Project layout

| Path | Contents |
|------|----------|
| `src/flight_bookings.hpp` | Solution |
| `tests/flight_bookings_test.cpp` | Tests |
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

* [v1-add-to-every-flight](../v1-add-to-every-flight/README.md): Add to every flight (`O(n · b)` time, `O(1)` space)
