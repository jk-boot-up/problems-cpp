# 71. Simplify Path — v2: Stack of directories

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Stack &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/simplify-path/)

## Problem

Convert an absolute Unix-style `path` to its **canonical** form:
* `.` means the current directory and `..` the parent directory (staying at `/` if already there);
* multiple slashes count as one; other names, including `...`, are directory names;
* the result starts with one `/`, separates directories with single slashes and has no trailing slash.

**Example 1**
```
Input:  path = "/home//foo/"
Output: "/home/foo"
```

**Example 2**
```
Input:  path = "/a/./b/../../c/"
Output: "/c"
```

**Example 3**
```
Input:  path = "/.../a/../b/c/../d/./"
Output: "/.../b/d"
```

**Constraints**
* `1 <= path.length <= 3000`; letters, digits, `.`, `/`, `_`; starts with `/`.

## Approach: Stack of directories

> Split on '/', push real directory names, pop on '..', ignore '.' and empty parts.

**Stack.** Split on `/`. Skip empty parts and `.`; for `..` pop if possible; otherwise push the name. Join the stack from bottom
to top with `/`.

* Time: **O(n)** — splitting and joining are linear.
* Space: **O(n)** — the parts and the stack.

## Project layout

| Path | Contents |
|------|----------|
| `src/simplify_path.hpp` | Solution |
| `src/string_utils.hpp` | Small string functions such as `split` and `join` |
| `tests/simplify_path_test.cpp` | Tests |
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

* [v1-from-the-right](../v1-from-the-right/README.md): From the right (`O(n)` time, `O(n)` space)
