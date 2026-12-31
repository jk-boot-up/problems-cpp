# 535. Encode and Decode TinyURL — v2: Counter in base 62

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Design &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/encode-and-decode-tinyurl/)

## Problem

Design `encode(longUrl)`, which returns a short URL, and `decode(shortUrl)`, which returns the original one. How the short code is made is up to you.

**Example**
```
encode("https://leetcode.com/problems/design-tinyurl") → "http://tinyurl.com/…"
decode(that)                                          → the original URL
```

**Constraints**
* `1 <= url.length <= 10^4`

## Approach: Counter in base 62

> Number the links and write the number with 62 symbols; the number leads straight back to the link.

**Numbers as names.** Store each new link in a list; its index is unique. Writing the index in base 62 (digits, lower and upper case letters) keeps it short: six symbols are enough for 56 billion links. Decoding turns the symbols back into the index.

* Time: **O(L)** — reading or writing a URL of length `L`; the code itself has O(log n) symbols.
* Space: **O(n · L)** — the stored links.

## Project layout

| Path | Contents |
|------|----------|
| `src/tiny_url_codec.hpp` | Solution |
| `tests/tiny_url_codec_test.cpp` | Tests |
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

* [v1-random-codes](../v1-random-codes/README.md): Random codes (`O(L)` time, `O(n · L)` space)
