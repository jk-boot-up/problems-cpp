# 855. Exam Room — v1: Scan the sorted students

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Design &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/exam-room/)

## Problem

A room has seats `0` to `n - 1` in a row. `seat()` puts a student on the seat with the largest distance to the closest person (lowest number on ties; seat 0 if the room is empty) and returns it. `leave(p)` frees seat `p`.

**Example**
```
n = 10: seat() → 0, seat() → 9, seat() → 4, seat() → 2, leave(4), seat() → 5
```

**Constraints**
* `1 <= n <= 10^9`, up to `10^4` calls

## Approach: Scan the sorted students

> Keep the taken seats sorted and compare all gaps for each new student.

**Direct search.** Seat 0 has the distance of the first student, the last seat that of the last student, and between two neighbours the middle seat is best. Take the first largest.

* Time: **O(s)** — per call, `s` students in the room.
* Space: **O(s)** — the list of students.

## Project layout

| Path | Contents |
|------|----------|
| `src/exam_room.hpp` | Solution |
| `tests/exam_room_test.cpp` | Tests |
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

* [v2-gaps-in-a-sorted-set](../v2-gaps-in-a-sorted-set/README.md): Gaps in a sorted set (`O(log s)` time, `O(s)` space)
