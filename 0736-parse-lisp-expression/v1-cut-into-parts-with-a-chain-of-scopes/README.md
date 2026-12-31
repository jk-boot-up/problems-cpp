# 736. Parse Lisp Expression — v1: Cut into parts with a chain of scopes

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

## Approach: Cut into parts with a chain of scopes

> Split each expression into its parts and evaluate them with a scope that knows its parent.

**Closer to the definition.** A scope is a map with a pointer to the outer scope; a lookup goes outwards until the name is found. Nothing has to be removed. But each nested expression is copied and split again on every level.

* Time: **O(n · d)** — `d` is the nesting depth; O(n²) at worst.
* Space: **O(n · d)** — the copied parts on the recursion stack.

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

* [v2-one-stack-of-values-per-variable](../v2-one-stack-of-values-per-variable/README.md): One stack of values per variable (`O(n)` time, `O(n)` space)
