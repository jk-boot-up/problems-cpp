# 736. Parse Lisp Expression — v2: One stack of values per variable

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Recursion &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/parse-lisp-expression/)

## Problem

Evaluate an expression: an integer; a variable (starts with a lowercase letter); `(add e1 e2)`; `(mult e1 e2)`; or `(let v1 e1 v2 e2 … e)`, which assigns the variables one after another and returns `e`. A variable has the value from the innermost scope.

**Example**
```
"(let x 2 (mult x (let x 3 y 4 (add x y))))" → 14
"(let x 3 x 2 x)"                            → 2
"(let x 1 y 2 x (add x y) (add x y))"        → 5
```

**Constraints**
* `1 <= expression.length <= 2000`; all results fit into an `int`

## Approach: One stack of values per variable

> Read the text once; a let pushes new values and removes them at its end.

**Recursive descent.** A cursor moves through the text; each kind of expression has its own rule. Every variable has a stack of values, the top is the current one. When a `let` ends, the values it pushed are popped, so the outer values are visible again. In a `let`, a name directly before `)` is the final expression, otherwise it is assigned.

* Time: **O(n)** — each character is read a constant number of times.
* Space: **O(n)** — recursion and value stacks.

Hash lookups use `MyHashMap` / `MyHashSet`, our own hash table (bucket array, chaining, resizing), instead of `std::unordered_map`.

**In an interview**, use the hash table of the standard library. The algorithm stays the same:

| Here | Standard library |
|------|------------------|
| `MyHashMap<K, V> map;` | `std::unordered_map<K, V> map;` |
| `MyHashSet<T> set;` | `std::unordered_set<T> set;` |
| `map[key]`, `map.at(key)`, `contains`, `erase`, `size`, `empty` | the same |
| `std::optional<V> v = map.get(key);` | `auto it = map.find(key);`, then `it != map.end()` and `it->second` |
| `V* v = map.find(key);` | the same `find`; it returns an iterator instead of a pointer |
| `map.getOrDefault(key, x)` | `auto it = map.find(key);`, then `it == map.end() ? x : it->second` |
| `map.putIfAbsent(key, value)` | `map.try_emplace(key, value).second` |
| `for (const auto& e : map)` with `e.key`, `e.value` | `for (const auto& [key, value] : map)` |

`std::unordered_map` has no ready-made hash for `std::vector` or `std::pair` keys; pass your own hash function, or use `std::map`.

## Project layout

| Path | Contents |
|------|----------|
| `src/lisp_expression.hpp` | Solution |
| `src/my_hash_map.hpp` | Hash map written from scratch |
| `src/my_hash_set.hpp` | Hash set on top of it |
| `tests/lisp_expression_test.cpp` | Tests |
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
  engine (use the 🔊 *Narration* button to turn the voice on or off; Amy reads unless you choose another voice from the list). Keys: space = play/pause, ← / → = step, 1–9 = scenario.
* **Complexity:** time and space cost, plotted against the common growth curves, and compared with the other approaches.

Switch between Light, Medium and Dark themes in the header.

## Other approaches

* [v1-cut-into-parts-with-a-chain-of-scopes](../v1-cut-into-parts-with-a-chain-of-scopes/README.md): Cut into parts with a chain of scopes (`O(n · d)` time, `O(n · d)` space)
