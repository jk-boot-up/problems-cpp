# 1328. Break a Palindrome — v2: First letter that is not a

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/break-a-palindrome/)

## Problem

Replace exactly one character of a palindrome so that it is no palindrome any more and is as small as possible (alphabetically). Return it, or `""` if that is impossible.

**Example**
```
"abccba" → "aaccba"
"a"      → ""
```

**Constraints**
* `1 <= palindrome.length <= 1000`

## Approach: First letter that is not a

> Turn the first letter of the left half that is not an a into an a; if there is none, make the last letter a b.

**Improve as far left as possible.** The first letter that is not `a` should become `a`; because it is in the left half, its mirror image differs now. The middle letter cannot help, since changing it keeps the palindrome. If the left half is all `a`, the smallest harm is to change the last letter to `b`.

* Time: **O(n)** — half a pass.
* Space: **O(n)** — the result.

## Project layout

| Path | Contents |
|------|----------|
| `src/break_palindrome.hpp` | Solution |
| `tests/break_palindrome_test.cpp` | Tests |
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

* [v1-try-every-replacement](../v1-try-every-replacement/README.md): Try every replacement (`O(n²)` time, `O(n)` space)
