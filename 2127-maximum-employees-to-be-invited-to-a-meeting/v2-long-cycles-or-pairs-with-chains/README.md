# 2127. Maximum Employees to Be Invited to a Meeting — v2: Long cycles or pairs with chains

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Graph General &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-employees-to-be-invited-to-a-meeting/)

## Problem

Employee `i` only comes if seated next to `favorite[i]` at one round table. Return the largest number of employees that can be invited.

**Example**
```
[2,2,1,2]   → 3
[1,2,0]     → 3
[3,0,1,4,1] → 4
```

**Constraints**
* `2 <= n <= 10^5`, `favorite[i] != i`

## Approach: Long cycles or pairs with chains

> Either one whole cycle fills the table, or many pairs who like each other, each with a chain on both sides.

**Every component has one cycle.** In a cycle of three or more, everybody's two neighbours are fixed, so nobody else fits and it takes the whole table. In a cycle of two, each partner still has a free side, where the longest chain of admirers can sit; such groups can be placed side by side. First remove the nodes outside cycles in topological order, which computes the chain lengths. The answer is the longer of the longest cycle and the sum of all pairs with chains.

* Time: **O(n)** — each node is removed or visited in a cycle once.
* Space: **O(n)** — in-degrees, chain lengths and queue.

## Project layout

| Path | Contents |
|------|----------|
| `src/maximum_invitations.hpp` | Solution |
| `tests/maximum_invitations_test.cpp` | Tests |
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

* [v1-follow-the-chain-from-every-person](../v1-follow-the-chain-from-every-person/README.md): Follow the chain from every person (`O(n²)` time, `O(n)` space)
