# 412. Fizz Buzz — v1: Direct checks

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/fizz-buzz/)

## Problem

Return a list of `1..n` as strings where multiples of 3 are `"Fizz"`, multiples of 5 `"Buzz"`, multiples of both `"FizzBuzz"`.

**Example**
```
n = 5 → ["1","2","Fizz","4","Buzz"]
```

**Constraints**
* `1 <= n <= 10^4`

## Approach: Direct checks

> Check divisibility by 15 first, then by 3 and by 5.

**Build the label.** Append `"Fizz"` if divisible by 3 and `"Buzz"` if divisible by 5; if nothing was appended, use the number.

* Time: **O(n)** — one pass.
* Space: **O(1)** — apart from the output.

## Project layout

| Path | Contents |
|------|----------|
| `src/fizz_buzz.hpp` | Solution |
| `tests/fizz_buzz_test.cpp` | Tests |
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

* [v2-append-the-words](../v2-append-the-words/README.md): Append the words (`O(n)` time, `O(1)` space)
