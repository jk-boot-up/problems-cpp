# 150. Evaluate Reverse Polish Notation — v2: Operand stack

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Stack &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/evaluate-reverse-polish-notation/)

## Problem

Evaluate an arithmetic expression in **Reverse Polish Notation** given as `tokens`. Operators are `+ - * /`; each operand is an
integer or a sub-expression. Division truncates toward zero. The expression is always valid and fits in 32-bit integers.

**Example 1**
```
Input:  tokens = ["2","1","+","3","*"]
Output: 9   ((2 + 1) * 3)
```

**Example 2**
```
Input:  tokens = ["4","13","5","/","+"]
Output: 6   (4 + 13 / 5)
```

**Constraints**
* `1 <= tokens.length <= 10^4`

## Approach: Operand stack

> Numbers go on a stack; an operator pops two operands, applies itself and pushes the result.

**Stack.** Push numbers. For an operator, pop `b` then `a` (note the order), push `a op b`. The final stack holds the answer.

* Time: **O(n)** — one pass.
* Space: **O(n)** — the operand stack.

## Project layout

| Path | Contents |
|------|----------|
| `src/evaluate_rpn.hpp` | Solution |
| `tests/evaluate_rpn_test.cpp` | Tests |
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

* [v1-replace-step-by-step](../v1-replace-step-by-step/README.md): Replace step by step (`O(n²)` time, `O(n)` space)
