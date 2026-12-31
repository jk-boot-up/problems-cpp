# 313. Super Ugly Number — v2: One pointer per prime

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Dynamic Programming &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/super-ugly-number/)

## Problem

A **super ugly number** is a positive integer whose prime factors all appear in the array `primes`. Return the `n`-th super ugly number
(1 is the first). The answer fits in a 32-bit signed integer.

**Example**
```
n = 12, primes = [2,7,13,19] → 32
   (1,2,4,7,8,13,14,16,19,26,28,32)
n = 1,  primes = [2,3,5]     → 1
```

**Constraints**
* `1 <= n <= 10^5`, `1 <= primes.length <= 100`, primes are distinct and sorted

## Approach: One pointer per prime

> The three-pointer merge from Ugly Number II, with one pointer per prime.

**k-way merge.** Every super ugly number is a smaller one times some prime. Keep a pointer `idx[j]` per prime: the smallest number not
yet multiplied by `primes[j]`. The next number is the smallest candidate `ugly[idx[j]] * primes[j]`; advance every pointer that produced
it to skip duplicates. Candidates can exceed 32 bits, so use `long long`.

* Time: **O(n · k)** — `k` candidates per number.
* Space: **O(n + k)** — the sequence and pointers.

## Project layout

| Path | Contents |
|------|----------|
| `src/super_ugly_number.hpp` | Solution |
| `tests/super_ugly_number_test.cpp` | Tests |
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

* [v1-heap-of-candidates](../v1-heap-of-candidates/README.md): Heap of candidates (`O(n · k · log(n · k))` time, `O(n · k)` space)
