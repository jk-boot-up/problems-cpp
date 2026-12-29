"""1293. Shortest Path in a Grid with Obstacles Elimination"""

PROBLEM = dict(
    num=1293,
    slug='shortest-path-in-a-grid-with-obstacles-elimination',
    title='Shortest Path in a Grid with Obstacles Elimination',
    diff='Hard',
    topic='Shortest Path',
    spec=r"""
In a grid of 0 (empty) and 1 (obstacle), walk from the top-left to the bottom-right in the four directions. You may remove up to `k` obstacles. Return the fewest steps, or -1.

**Example**
```
[[0,0,0],[1,1,0],[0,0,0],[0,1,1],[0,0,0]], k = 1 → 6
[[0,1,1],[1,1,1],[1,0,0]], k = 1                 → -1
```

**Constraints**
* `1 <= m, n <= 40`, `1 <= k <= m * n`
""",
    test=r"""
static ShortestPathObstacles solution;

TEST(examples) {
    expectEqual(6, solution.shortestPath({{0, 0, 0}, {1, 1, 0}, {0, 0, 0}, {0, 1, 1}, {0, 0, 0}}, 1));
    expectEqual(-1, solution.shortestPath({{0, 1, 1}, {1, 1, 1}, {1, 0, 0}}, 1));
    expectEqual(0, solution.shortestPath({{0}}, 1));
    expectEqual(10, solution.shortestPath({{0, 0, 0}, {1, 1, 0}, {0, 0, 0}, {0, 1, 1}, {0, 0, 0}}, 0));
}
""",
    versions=[
        dict(
            name='BFS over all states',
            idea='Mark every combination of row, column and removals used, and search the three-dimensional state space.',
            approach=r"""
**Layered grid.** Treat `(row, col, used)` as a separate node: stepping onto an obstacle moves one layer down. A plain BFS with a visited cube finds the shortest path. It visits cells again even when that
cannot help.

* Time: **O(m · n · k)** — every state at most once.
* Space: **O(m · n · k)** — the visited cube.
""",
            code=r"""
class ShortestPathObstacles {
public:
    int shortestPath(const std::vector<std::vector<int>>& grid, int k) {
        int m = std::ssize(grid), n = std::ssize(grid[0]);
        std::vector<std::vector<std::vector<bool>>> seen(m,
                                                         std::vector<std::vector<bool>>(n, std::vector<bool>(k + 1)));
        std::queue<std::vector<int>> queue;
        queue.push({0, 0, 0, 0});
        seen[0][0][0] = true;
        std::vector<int> d = {0, 1, 0, -1, 0};
        while (!queue.empty()) {
            std::vector<int> s = std::move(queue.front());
            queue.pop();
            if (s[0] == m - 1 && s[1] == n - 1) return s[3];
            for (int i = 0; i < 4; ++i) {
                int r = s[0] + d[i], c = s[1] + d[i + 1];
                if (r < 0 || c < 0 || r == m || c == n) continue;
                int used = s[2] + grid[r][c];
                if (used > k || seen[r][c][used]) continue;
                seen[r][c][used] = true;
                queue.push({r, c, used, s[3] + 1});
            }
        }
        return -1;
    }
};
""",
            tc='exp',
            sc='exp',
            trace=r"""
function run(g, k) {
  const m = g.length, n = g[0].length, lay = Array.from({ length: k + 1 }, () => g.map(r => r.map(() => ''))); lay[0][0][0] = 0; let L = [[0, 0, 0]]; const V = () => lay.map((x, i) => A.grid(`steps with ${i} removed`, x));
  A.step('One copy of the grid for each number of removed obstacles.', A.grid('grid', g), V());
  for (let s = 0; L.length; s++) { const e = L.find(([r, c]) => r === m - 1 && c === n - 1); if (e) { A.step(`Goal reached in ${s} steps with ${e[2]} removed.`, V(), A.text('Result', s, 'ok')); return; } const N = []; for (const [r, c, u] of L) for (const [a, b] of [[r + 1, c], [r - 1, c], [r, c + 1], [r, c - 1]]) { if (g[a]?.[b] === undefined) continue; const w = u + g[a][b]; if (w > k || lay[w][a][b] !== '') continue; lay[w][a][b] = s + 1; N.push([a, b, w]); } A.step(`${N.length} states are ${s + 1} step${s ? 's' : ''} away.`, V()); L = N; }
  A.step('The goal cannot be reached.', A.text('Result', -1, 'bad'));
}
A.scenario('One removal saves four steps', 'k = 1', () => run([[0, 0, 0], [1, 1, 0], [0, 0, 0], [0, 1, 1], [0, 0, 0]], 1));
""",
        ),
        dict(
            name='BFS that remembers spare removals',
            idea='A cell is worth visiting again only if you arrive with more removals left than before.',
            approach=r"""
**State with a budget.** BFS over `(row, col, removals left)` reaches each state with the fewest steps. For each cell store the most removals left on any visit so far; an arrival with no more than that
is useless, because the earlier visit was at least as good in both respects. If `k` covers the obstacles on a straight path (`k >= m + n - 3`), the answer
is simply `m + n - 2`.

* Time: **O(m · n · k)** — each cell is queued at most `k + 1` times.
* Space: **O(m · n)** — the best budget per cell, plus the queue.
""",
            code=r"""
class ShortestPathObstacles {
public:
    int shortestPath(const std::vector<std::vector<int>>& grid, int k) {
        int m = std::ssize(grid), n = std::ssize(grid[0]);
        if (k >= m + n - 3) return m + n - 2;
        std::vector<std::vector<int>> best(m, std::vector<int>(n, -1));
        best[0][0] = k;
        std::queue<std::vector<int>> queue;
        queue.push({0, 0, k});
        std::vector<int> d = {0, 1, 0, -1, 0};
        for (int steps = 0; !queue.empty(); ++steps) {
            for (int size = std::ssize(queue); size > 0; --size) {
                std::vector<int> s = std::move(queue.front());
                queue.pop();
                if (s[0] == m - 1 && s[1] == n - 1) return steps;
                for (int i = 0; i < 4; ++i) {
                    int r = s[0] + d[i], c = s[1] + d[i + 1];
                    if (r < 0 || c < 0 || r == m || c == n) continue;
                    int left = s[2] - grid[r][c];
                    if (left <= best[r][c]) continue;
                    best[r][c] = left;
                    queue.push({r, c, left});
                }
            }
        }
        return -1;
    }
};
""",
            trace=r"""
function run(g, k) {
  const m = g.length, n = g[0].length, best = g.map(r => r.map(() => -1)); best[0][0] = k; let L = [[0, 0, k]]; const V = hl => [A.grid('grid', g, { hl }), A.grid('most removals left', best.map(r => r.map(v => v < 0 ? '' : v)))];
  A.step(`Start with ${k} removal${k === 1 ? '' : 's'}.`, V({ '0,0': 'cur' }));
  for (let s = 0; L.length; s++) { if (L.some(([r, c]) => r === m - 1 && c === n - 1)) { A.step(`The goal is reached after ${s} steps.`, V({ [`${m - 1},${n - 1}`]: 'ok' }), A.text('Result', s, 'ok')); return; } const N = [], hl = {}; for (const [r, c, q] of L) for (const [a, b] of [[r + 1, c], [r - 1, c], [r, c + 1], [r, c - 1]]) { if (g[a]?.[b] === undefined) continue; const l = q - g[a][b]; if (l <= best[a][b]) continue; best[a][b] = l; N.push([a, b, l]); hl[`${a},${b}`] = g[a][b] ? 'alt' : 'cur'; } A.step(N.length ? `Step ${s + 1}: ${N.length} new or better arrivals. Purple cells used a removal.` : 'No better arrivals are left.', V(hl)); L = N; }
  A.step('The goal cannot be reached.', A.text('Result', -1, 'bad'));
}
A.scenario('One removal saves four steps', 'k = 1', () => run([[0, 0, 0], [1, 1, 0], [0, 0, 0], [0, 1, 1], [0, 0, 0]], 1));
A.scenario('Not enough removals', 'k = 1', () => run([[0, 1, 1], [1, 1, 1], [1, 0, 0]], 1));
""",
        ),
    ],
)
