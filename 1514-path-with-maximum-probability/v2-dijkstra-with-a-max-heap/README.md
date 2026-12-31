# 1514. Path with Maximum Probability — v2: Dijkstra with a max-heap

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Shortest Path &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/path-with-maximum-probability/)

## Problem

An undirected graph has `n` nodes; edge `edges[i]` succeeds with probability `succProb[i]`. Return the highest probability of a path from
`start` to `end` (the product of its edges), or 0 if there is none.

**Example**
```
n = 3, edges = [[0,1],[1,2],[0,2]], succProb = [0.5,0.5,0.2], start = 0, end = 2 → 0.25
n = 3, edges = [[0,1],[1,2],[0,2]], succProb = [0.5,0.5,0.3], start = 0, end = 2 → 0.3
```

**Constraints**
* `2 <= n <= 10^4`, up to `2 * 10^4` edges, `0 <= succProb[i] <= 1`

## Approach: Dijkstra with a max-heap

> Dijkstra works for products of probabilities in [0, 1]: a path can only get less likely as it grows.

**Dijkstra, maximising.** Multiplying by a probability never increases a value, just as adding a non-negative weight never decreases a
distance. So the node with the highest known probability is final when it is popped from a max-heap. Relax each neighbour with
`best[u] * p`; skip stale heap entries.

* Time: **O((V + E) log V)** — each edge can add a heap entry, and each heap operation is logarithmic.
* Space: **O(V + E)** — adjacency and heap.

## Project layout

| Path | Contents |
|------|----------|
| `src/max_probability_path.hpp` | Solution |
| `tests/max_probability_path_test.cpp` | Tests |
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

* [v1-repeated-passes-over-the-edges](../v1-repeated-passes-over-the-edges/README.md): Repeated passes over the edges (`O(V · E)` time, `O(V)` space)
