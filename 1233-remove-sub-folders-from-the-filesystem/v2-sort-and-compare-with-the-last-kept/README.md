# 1233. Remove Sub-Folders from the Filesystem — v2: Sort and compare with the last kept

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Trie &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/remove-sub-folders-from-the-filesystem/)

## Problem

Remove every folder that lies inside another folder of the list. Return the remaining ones in any order.

**Example**
```
["/a","/a/b","/c/d","/c/d/e","/c/f"] → ["/a","/c/d","/c/f"]
["/a","/a/b/c","/a/b/d"]             → ["/a"]
["/a/b/c","/a/b/ca","/a/b/d"]        → all three
```

**Constraints**
* up to `4 * 10^4` folders of length up to 100

## Approach: Sort and compare with the last kept

> After sorting, a parent comes directly before its sub-folders.

**Alphabetical order.** Sort the paths. A sub-folder starts with its parent plus `/`, so compare each path only with the last folder kept.

* Time: **O(n log n · L)** — sorting strings of length up to `L`.
* Space: **O(n)** — the answer and the sort buffer.

## Project layout

| Path | Contents |
|------|----------|
| `src/remove_sub_folders.hpp` | Solution |
| `tests/remove_sub_folders_test.cpp` | Tests |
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

* [v1-look-up-all-parents](../v1-look-up-all-parents/README.md): Look up all parents (`O(n · L²)` time, `O(n · L)` space)
* [v3-trie-of-folder-names](../v3-trie-of-folder-names/README.md): Trie of folder names (`O(C)` time, `O(C)` space)
