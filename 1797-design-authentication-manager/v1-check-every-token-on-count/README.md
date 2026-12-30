# 1797. Design Authentication Manager — v1: Check every token on count

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Design &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/design-authentication-manager/)

## Problem

Tokens expire `timeToLive` seconds after they are generated or renewed. Implement `generate(id, now)`, `renew(id, now)` (ignored for missing or expired tokens) and
`countUnexpiredTokens(now)`. A token expiring at time `t` is already dead at time `t`. Times strictly increase.

**Example**
```
timeToLive = 5
renew("aaa",1) ignored, generate("aaa",2), count(6) → 1
generate("bbb",7), renew("aaa",8) ignored (expired at 7), renew("bbb",10), count(15) → 0
```

**Constraints**
* up to `2000` calls of each kind

## Approach: Check every token on count

> Store the expiry of each token and count those later than now.

**Lazy map.** `generate` stores `now + timeToLive`. `renew` updates it only if the stored expiry is still in the future. Counting scans all tokens ever
created.

* Time: **O(n)** — per count; the others are O(1).
* Space: **O(n)** — expired tokens are never removed.

Hash lookups use `MyHashMap` / `MyHashSet`, our own hash table (bucket array, chaining, resizing), instead of `std::unordered_map`.

## Project layout

| Path | Contents |
|------|----------|
| `src/authentication_manager.hpp` | Solution |
| `src/my_hash_map.hpp` | Hash map written from scratch |
| `src/my_hash_set.hpp` | Hash set on top of it |
| `tests/authentication_manager_test.cpp` | Tests |
| `tests/my_hash_map_test.cpp` | Tests of the hash table |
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
  engine (use the 🔊 *Narration* button to turn the voice on or off; a female voice, Samantha when installed, is preferred). Keys: space = play/pause, ← / → = step, 1–9 = scenario.
* **Complexity:** time and space cost, plotted against the common growth curves, and compared with the other approaches.

Switch between Light, Medium and Dark themes in the header.

## Other approaches

* [v2-expiry-order-with-a-linked-queue](../v2-expiry-order-with-a-linked-queue/README.md): Expiry order with a linked queue (`O(1)` time, `O(n)` space)
