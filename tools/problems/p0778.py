"""778. Swim in Rising Water"""

PROBLEM = dict(
    num=778,
    slug='swim-in-rising-water',
    title='Swim in Rising Water',
    diff='Hard',
    topic='Graph General',
    spec=r"""
`grid[i][j]` is the elevation of a cell in an `n × n` grid. At time `t` the water level is `t`, and you can swim between adjacent cells whose
elevations are both at most `t`. Return the least time to go from the top-left to the bottom-right.

**Example**
```
[[0,2],[1,3]] → 3
```

**Constraints**
* `1 <= n <= 50`; values are a permutation of `0 .. n²-1`.
""",
    test=r"""
static SwimInRisingWater solution;

TEST(examples) {
    expectEqual(3, solution.swimInWater({{0, 2}, {1, 3}}));
    expectEqual(
        16, solution.swimInWater(
                {{0, 1, 2, 3, 4}, {24, 23, 22, 21, 5}, {12, 13, 14, 15, 16}, {11, 17, 18, 19, 20}, {10, 9, 8, 7, 6}}));
}
""",
    versions=[
        dict(
            name='Try every water level',
            idea='Raise the water step by step and test each time whether the goal can be reached.',
            approach=r"""
**Repeated search.** At time `t`, all cells with height up to `t` can be used. The first level with a way to the goal is the answer. Each level searches from the beginning.

* Time: **O(n⁴)** — up to `n²` levels with a search over `n²` cells.
* Space: **O(n²)** — marks and stack.
""",
            code=r"""
class SwimInRisingWater {
public:
    int swimInWater(const std::vector<std::vector<int>>& grid) {
        int time = std::max(grid[0][0], grid.back()[std::ssize(grid) - 1]);
        while (!reaches(grid, time)) ++time;
        return time;
    }

private:
    bool reaches(const std::vector<std::vector<int>>& grid, int time) {
        int n = std::ssize(grid);
        std::vector<bool> seen(n * n);
        std::stack<int> stack;
        stack.push(0);
        seen[0] = true;
        while (!stack.empty()) {
            int cell = stack.top();
            stack.pop();
            if (cell == n * n - 1) return true;
            for (const std::vector<int>& d : std::vector<std::vector<int>>{{-1, 0}, {1, 0}, {0, -1}, {0, 1}}) {
                int r = cell / n + d[0], c = cell % n + d[1];
                if (r < 0 || c < 0 || r == n || c == n || grid[r][c] > time || seen[r * n + c]) continue;
                seen[r * n + c] = true;
                stack.push(r * n + c);
            }
        }
        return false;
    }
};
""",
            tc='n3',
            sc='n2',
            trace=r"""
function run(G) {
  const n = G.length; let t = Math.max(G[0][0], G[n - 1][n - 1]); A.step(`Start and goal need at least the level ${t}.`, A.grid('grid', G)); for (; ; t++) { const S = new Set(['0,0']), Q = [[0, 0]]; while (Q.length) { const [r, c] = Q.pop(); for (const [a, b] of [[r - 1, c], [r + 1, c], [r, c - 1], [r, c + 1]]) if (G[a]?.[b] <= t && !S.has(`${a},${b}`)) { S.add(`${a},${b}`); Q.push([a, b]); } } const o = S.has(`${n - 1},${n - 1}`); A.step(`Level ${t}: ${S.size} cell${S.size > 1 ? 's' : ''} reached, ${o ? 'the goal is among them' : 'the goal is not'}.`, A.grid('grid', G, { hl: Object.fromEntries([...S].map(k => [k, o ? 'ok' : 'sel'])) }), A.vars({ level: t })); if (o) { A.step(`${t}.`, A.text('Result', t, 'ok')); return; } }
}
A.scenario('Three rows', '3 × 3 grid', () => run([[0, 3, 5], [1, 8, 7], [2, 6, 4]]));
A.scenario('Four rows', '4 × 4 grid', () => run([[3, 0, 9, 1], [4, 13, 2, 8], [5, 6, 14, 15], [7, 12, 11, 10]]));
""",
        ),
        dict(
            name='Join cells as the water rises',
            idea='Each time step floods exactly one cell; union-find joins it with wet neighbours.',
            approach=r"""
**Union-find.** All heights from 0 to `n² - 1` occur once, so the cell for each time is known. After flooding a cell, join it with its wet neighbours. As soon as start and goal are in one group, the time is found.

* Time: **O(n² · α(n))** — four joins per cell; `α` is practically constant.
* Space: **O(n²)** — positions and parents.
""",
            code=r"""
class SwimInRisingWater {
public:
    int swimInWater(const std::vector<std::vector<int>>& grid) {
        int n = std::ssize(grid);
        std::vector<int> cellAt(n * n);
        std::vector<int> parent(n * n);
        for (int i = 0; i < n * n; ++i) {
            cellAt[grid[i / n][i % n]] = i;
            parent[i] = i;
        }
        for (int time = 0; time < n * n; ++time) {
            int r = cellAt[time] / n, c = cellAt[time] % n;
            for (const std::vector<int>& d : std::vector<std::vector<int>>{{-1, 0}, {1, 0}, {0, -1}, {0, 1}}) {
                int a = r + d[0], b = c + d[1];
                if (a < 0 || b < 0 || a == n || b == n || grid[a][b] > time) continue;
                parent[find(parent, a * n + b)] = find(parent, r * n + c);
            }
            if (find(parent, 0) == find(parent, n * n - 1)) return time;
        }
        return -1;
    }

private:
    int find(std::vector<int>& parent, int x) {
        while (parent[x] != x) x = parent[x] = parent[parent[x]];
        return x;
    }
};
""",
            tc='n2',
            sc='n2',
            trace=r"""
function run(G) {
  const n = G.length, P = [...Array(n * n).keys()], f = x => (P[x] === x ? x : f(P[x])), at = []; G.forEach((q, r) => q.forEach((x, c) => (at[x] = [r, c]))); A.step('The water rises by one per step.', A.grid('grid', G)); for (let t = 0; t < n * n; t++) { const [r, c] = at[t]; let j = 0; for (const [a, b] of [[r - 1, c], [r + 1, c], [r, c - 1], [r, c + 1]]) if (G[a]?.[b] <= t) { P[f(a * n + b)] = f(r * n + c); j++; } const H = {}; for (let u = 0; u <= t; u++) { const [a, b] = at[u], k = f(a * n + b); H[`${a},${b}`] = k === f(0) && G[0][0] <= t ? 'ok' : k === f(n * n - 1) ? 'alt' : 'sel'; } const o = f(0) === f(n * n - 1); H[`${r},${c}`] = 'cur'; A.step(`Time ${t}: cell (${r}, ${c}) is flooded${j ? ` and joined with ${j} neighbour${j > 1 ? 's' : ''}` : ''}.`, A.grid('grid', G, { hl: H })); if (o) { A.step(`Start and goal are connected at time ${t}.`, A.text('Result', t, 'ok')); return; } }
}
A.scenario('Three rows', '3 × 3 grid', () => run([[0, 3, 5], [1, 8, 4], [2, 6, 7]]));
A.scenario('Four rows', '4 × 4 grid', () => run([[3, 0, 9, 1], [4, 13, 2, 8], [5, 6, 12, 14], [15, 7, 10, 11]]));
""",
        ),
        dict(
            name='Min-heap on path maximum',
            idea="Dijkstra where a path's cost is its highest cell: always expand the lowest reachable cell next.",
            approach=r"""
**Minimax Dijkstra.** A path's cost is the maximum elevation on it. Pop the cell with the smallest current maximum from a heap, push its
unvisited neighbours with cost `max(current, elevation)`. The first time the target is popped, its cost is the answer.

* Time: **O(n² log n)** — each cell is pushed once into a heap of size up to n².
* Space: **O(n²)** — visited grid and heap.
""",
            code=r"""
class SwimInRisingWater {
public:
    int swimInWater(const std::vector<std::vector<int>>& grid) {
        int n = std::ssize(grid);
        std::vector<std::vector<bool>> seen(n, std::vector<bool>(n));
        auto heapOrder = [](const std::vector<int>& a, const std::vector<int>& b) { return a[0] > b[0]; };
        std::priority_queue<std::vector<int>, std::vector<std::vector<int>>, decltype(heapOrder)> heap(heapOrder);
        heap.push({grid[0][0], 0, 0});
        seen[0][0] = true;
        std::vector<std::vector<int>> dirs = {{1, 0}, {-1, 0}, {0, 1}, {0, -1}};
        while (true) {
            std::vector<int> cur = heap.top();
            heap.pop();
            if (cur[1] == n - 1 && cur[2] == n - 1) return cur[0];
            for (const std::vector<int>& d : dirs) {
                int r = cur[1] + d[0], c = cur[2] + d[1];
                if (r >= 0 && r < n && c >= 0 && c < n && !seen[r][c]) {
                    seen[r][c] = true;
                    heap.push({std::max(cur[0], grid[r][c]), r, c});
                }
            }
        }
    }
};
""",
            trace=r"""
function run(g) {
  const n = g.length, seen = new Set(['0,0']), heap = [[g[0][0], 0, 0]], done = {};
  A.step('A path costs as much as its highest cell. Always continue from the lowest frontier cell.', A.grid('elevations', g, { hl: { '0,0': 'cur' } }));
  while (true) {
    heap.sort((a, b) => a[0] - b[0]); const [t, r, c] = heap.shift();
    done[`${r},${c}`] = 'ok';
    if (r === n - 1 && c === n - 1) { A.step(`Reached the corner. The highest cell on the best path is ${t}, so the answer is ${t}.`, A.grid('elevations', g, { hl: done }), A.text('Result', t, 'ok')); return; }
    for (const [dr, dc] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) { const a = r + dr, b = c + dc, k = `${a},${b}`; if (a >= 0 && a < n && b >= 0 && b < n && !seen.has(k)) { seen.add(k); heap.push([Math.max(t, g[a][b]), a, b]); } }
    A.step(`Swim to (${r},${c}); the water must be at least ${t}. Add its neighbours to the frontier.`, A.grid('elevations', g, { hl: { ...done, ...Object.fromEntries(heap.map(([, a, b]) => [`${a},${b}`, 'sel'])), [`${r},${c}`]: 'cur' } }));
  }
}
A.scenario('Spiral', '5 × 5 grid', () => run([[0, 1, 2, 3, 4], [24, 23, 22, 21, 5], [12, 13, 14, 15, 16], [11, 17, 18, 19, 20], [10, 9, 8, 7, 6]]));
""",
        ),
    ],
)
