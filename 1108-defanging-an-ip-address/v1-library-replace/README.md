# 1108. Defanging an IP Address — v1: Library replace

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Strings &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/defanging-an-ip-address/)

## Problem

Return the IP address with every `.` replaced by `[.]`.

**Example**
```
"1.1.1.1" → "1[.]1[.]1[.]1"
```

**Constraints**
* a valid IPv4 address

## Approach: Library replace

> Let a replace function do the work.

**One call.** `replace` works with plain text; `replaceAll` would treat the dot as a regular expression.

* Time: **O(n)** — one pass inside the library.
* Space: **O(n)** — the result.

## Project layout

| Path | Contents |
|------|----------|
| `src/defang_ip_address.hpp` | Solution |
| `src/string_utils.hpp` | Small string functions such as `split` and `join` |
| `tests/defang_ip_address_test.cpp` | Tests |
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

* [v2-copy-with-replacement](../v2-copy-with-replacement/README.md): Copy with replacement (`O(n)` time, `O(n)` space)
