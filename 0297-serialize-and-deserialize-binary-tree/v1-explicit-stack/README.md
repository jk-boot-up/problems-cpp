# 297. Serialize and Deserialize Binary Tree — v1: Explicit stack

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Binary Tree General &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/serialize-and-deserialize-binary-tree/)

## Problem

Design `serialize(TreeNode*)` → `string` and `deserialize(string)` → `TreeNode*` so that deserializing a serialized tree reproduces it
exactly. Any format is allowed.

**Example**
```
[1,2,3,null,null,4,5] → "1,2,#,#,3,4,#,#,5,#,#" → [1,2,3,null,null,4,5]
```

**Constraints**
* `0 <= n <= 10^4`; `-1000 <= Node.val <= 1000`

## Approach: Explicit stack

> The same text format, but without recursion.

**Write.** A stack holds the nodes still to be written, empty places included. The right child is pushed first, so the left one is written first.
**Read.** The stack holds nodes whose right child is still missing. Each new token belongs to the top: first as its left child, after a `#` as its right child. A node whose right child has been set leaves the stack. Very deep trees cannot overflow the call stack.

* Time: **O(n)** — each node is pushed and popped once.
* Space: **O(n)** — text and stack.

Nodes are plain pointers, as on LeetCode, where nobody frees them. Here they are freed when the program ends.

## Project layout

| Path | Contents |
|------|----------|
| `src/codec.hpp` | Solution |
| `src/string_utils.hpp` | Small string functions such as `split` and `join` |
| `src/tree_node.hpp` | Binary tree node |
| `tests/codec_test.cpp` | Tests |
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

* [v2-preorder-with-null-markers](../v2-preorder-with-null-markers/README.md): Preorder with null markers (`O(n)` time, `O(n)` space)
