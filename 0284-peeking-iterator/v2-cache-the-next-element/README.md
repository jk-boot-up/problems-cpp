# 284. Peeking Iterator — v2: Cache the next element

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Design &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/peeking-iterator/)

## Problem

Wrap an `Iterator` in a `PeekingIterator` that also supports `peek()`, which returns the next element **without** advancing.

* `PeekingIterator(Iterator it)`
* `int next()`, `bool hasNext()`, `int peek()`

**Example**
```
iterator over [1,2,3]
next() → 1, peek() → 2, next() → 2, next() → 3, hasNext() → false
```

**Constraints**
* `1 <= length <= 1000`; `next` and `peek` are only called when an element remains

## Approach: Cache the next element

> Read one element ahead and keep it in a field; peek returns it, next hands it over and reads the next one.

**One element of look-ahead.** In the constructor, pull the first element (if any) into `ahead`. `peek` returns `ahead`. `next` returns
`ahead` and refills it from the inner iterator. `ahead` is a `std::optional`, which is empty when nothing is left.

* Time: **O(1)** — per call.
* Space: **O(1)** — one cached element.

## Project layout

| Path | Contents |
|------|----------|
| `src/peeking_iterator.hpp` | Solution |
| `tests/peeking_iterator_test.cpp` | Tests |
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

* [v1-copy-everything](../v1-copy-everything/README.md): Copy everything (`O(n)` time, `O(n)` space)
