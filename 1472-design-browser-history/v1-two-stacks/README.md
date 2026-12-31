# 1472. Design Browser History — v1: Two stacks

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Design &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/design-browser-history/)

## Problem

A browser starts on `homepage`. `visit(url)` opens a page and clears the forward history. `back(steps)` and `forward(steps)` move as far as possible up to `steps` and return the current page.

**Example**
```
visit google, facebook, youtube; back(1) → facebook, back(1) → google
forward(1) → facebook; visit linkedin; forward(2) → linkedin
back(2) → google, back(7) → leetcode
```

**Constraints**
* up to `5000` calls, `1 <= steps <= 100`

## Approach: Two stacks

> Pages behind and pages ahead are two stacks; steps move pages between them.

**Move page by page.** `back` pushes the current page on the forward stack and pops the previous one; `forward` does the reverse. `visit` clears the forward stack.

* Time: **O(steps)** — per move; clearing is paid for by earlier visits.
* Space: **O(n)** — both stacks.

## Project layout

| Path | Contents |
|------|----------|
| `src/browser_history.hpp` | Solution |
| `tests/browser_history_test.cpp` | Tests |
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

* [v2-array-with-two-bounds](../v2-array-with-two-bounds/README.md): Array with two bounds (`O(1)` time, `O(n)` space)
