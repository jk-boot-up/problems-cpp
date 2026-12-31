# 284. Peeking Iterator — v1: Copy everything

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

## Approach: Copy everything

> Read all elements into a list and remember a position.

**Random access.** In a list, `peek` is just a look at the current position. But all elements are read in advance, which is impossible for endless iterators and wasteful if only a few elements are used.

* Time: **O(n)** — for the constructor; O(1) for the other operations.
* Space: **O(n)** — the copy.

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

* [v2-cache-the-next-element](../v2-cache-the-next-element/README.md): Cache the next element (`O(1)` time, `O(1)` space)
