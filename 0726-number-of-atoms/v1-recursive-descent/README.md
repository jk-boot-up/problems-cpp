# 726. Number of Atoms — v1: Recursive descent

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Stack &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/number-of-atoms/)

## Problem

Count the atoms in a chemical formula with element names (capital letter plus small letters), numbers and nested parentheses. Return the names in alphabetical order, each followed by its count if it is above 1.

**Example**
```
"H2O"           → "H2O"
"Mg(OH)2"       → "H2MgO2"
"K4(ON(SO3)2)2" → "K4N2O14S4"
```

**Constraints**
* `1 <= formula.length <= 1000`

## Approach: Recursive descent

> Parse a group with a recursive call that returns its counts.

**Grammar.** A formula is a sequence of units; a unit is an element or a group in brackets, followed by an optional number. The call for a group returns a map, whose counts are multiplied and merged into the outer map.

* Time: **O(n²)** — with deep nesting, counts are merged once per level.
* Space: **O(n)** — recursion and maps.

## Project layout

| Path | Contents |
|------|----------|
| `src/number_of_atoms.hpp` | Solution |
| `tests/number_of_atoms_test.cpp` | Tests |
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

* [v2-read-from-right-to-left](../v2-read-from-right-to-left/README.md): Read from right to left (`O(n log n)` time, `O(n)` space)
