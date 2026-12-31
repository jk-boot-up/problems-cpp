# 282. Expression Add Operators — v2: Backtracking with the last operand

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Backtracking &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/expression-add-operators/)

## Problem

Given a digit string `num` and an integer `target`, insert `+`, `-` or `*` between digits (or nothing, to join digits into one number) and
return every expression that evaluates to `target`. Numbers must not have leading zeros (`"05"` is not allowed, `"0"` is).

**Example**
```
num = "123", target = 6   → ["1*2*3","1+2+3"]
num = "232", target = 8   → ["2*3+2","2+3*2"]
num = "105", target = 5   → ["1*0+5","10-5"]
num = "3456237490", target = 9191 → []
```

**Constraints**
* `1 <= num.length <= 10`, `-2^31 <= target <= 2^31 - 1`

## Approach: Backtracking with the last operand

> Backtrack over where numbers end and which operator joins them; remember the last term so * can undo it.

**Track the last term.** Choose the next number `cur = num[pos..i]`, then try each operator. For `+` and `-` the value changes by `±cur` and
the last term becomes `±cur`. For `*`, multiplication binds tighter, so undo the last term and apply it multiplied:
`value - last + last * cur`, with the new last term `last * cur`. Stop extending a number that starts with `0`. Use `long long`.

* Time: **O(4ⁿ · n)** — up to 4 choices between digits, and building each expression.
* Space: **O(n)** — recursion depth and the expression buffer.

## Project layout

| Path | Contents |
|------|----------|
| `src/expression_add_operators.hpp` | Solution |
| `tests/expression_add_operators_test.cpp` | Tests |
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

* [v1-build-and-evaluate-all-expressions](../v1-build-and-evaluate-all-expressions/README.md): Build and evaluate all expressions (`O(4ⁿ · n)` time, `O(n)` space)
