# 386. Lexicographical Numbers — v1: Sort as texts

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Trie &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/lexicographical-numbers/)

## Problem

Return the numbers `1..n` sorted in **lexicographical** (dictionary) order, in O(n) time and O(1) extra space.

**Example**
```
n = 13 → [1,10,11,12,13,2,3,4,5,6,7,8,9]
n = 2  → [1,2]
```

**Constraints**
* `1 <= n <= 5 * 10^4`

## Approach: Sort as texts

> Convert the numbers to texts and sort them.

**Library sort.** The order of the texts is exactly the wanted order. The sort does not use that the numbers form a regular pattern.

* Time: **O(n log n · log n)** — `n log n` comparisons of up to `log n` digits.
* Space: **O(n)** — the texts.

## Project layout

| Path | Contents |
|------|----------|
| `src/lexicographical_numbers.hpp` | Solution |
| `tests/lexicographical_numbers_test.cpp` | Tests |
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

* [v2-recursion-over-the-digits](../v2-recursion-over-the-digits/README.md): Recursion over the digits (`O(n)` time, `O(log n)` space)
* [v3-iterative-pre-order-walk](../v3-iterative-pre-order-walk/README.md): Iterative pre-order walk (`O(n)` time, `O(1)` space)
