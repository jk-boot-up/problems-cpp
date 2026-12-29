"""934. Shortest Bridge"""

PROBLEM = dict(
    num=934,
    slug='shortest-bridge',
    title='Shortest Bridge',
    diff='Medium',
    topic='Graph BFS',
    spec=r"""
An `n x n` grid contains exactly two islands of `1`s (4-directional). Return the smallest number of `0`s that must be flipped to join them.

**Example**
```
[[0,1],[1,0]]             → 1
[[0,1,0],[0,0,0],[0,0,1]] → 2
[[1,1,1,1,1],[1,0,0,0,1],[1,0,1,0,1],[1,0,0,0,1],[1,1,1,1,1]] → 1
```

**Constraints**
* `2 <= n <= 100`
""",
    test=r"""
static ShortestBridge solution;

TEST(examples) {
    expectEqual(1, solution.shortestBridge({{0, 1}, {1, 0}}));
    expectEqual(2, solution.shortestBridge({{0, 1, 0}, {0, 0, 0}, {0, 0, 1}}));
    expectEqual(1, solution.shortestBridge(
                       {{1, 1, 1, 1, 1}, {1, 0, 0, 0, 1}, {1, 0, 1, 0, 1}, {1, 0, 0, 0, 1}, {1, 1, 1, 1, 1}}));
    expectEqual(3, solution.shortestBridge({{1, 0, 0, 0}, {0, 0, 0, 0}, {0, 0, 1, 0}, {0, 0, 1, 1}}));
}
""",
    versions=[
        dict(
            name='Compare all pairs of land cells',
            idea='List the cells of both islands; the bridge between two cells needs |Δrow| + |Δcol| − 1 flips.',
            approach=r"""
**Brute force.** Flood fill splits the land into two lists. A straight (Manhattan) path between a cell of each needs `distance - 1` flips; take the minimum
over all pairs.

* Time: **O(n^4)** — both islands can hold about n² / 2 cells.
* Space: **O(n²)** — the two lists.
""",
            code=r"""
class ShortestBridge {
public:
    int shortestBridge(const std::vector<std::vector<int>>& grid) {
        int n = std::ssize(grid);
        std::vector<std::vector<int>> g(n);
        for (int i = 0; i < n; ++i) g[i] = grid[i];
        std::vector<std::vector<std::vector<int>>> islands;
        for (int r = 0; r < n; ++r) {
            for (int c = 0; c < n; ++c) {
                if (g[r][c] == 1) {
                    islands.emplace_back();
                    fill(g, r, c, islands.back());
                }
            }
        }
        int best = INT_MAX;
        for (const std::vector<int>& a : islands[0])
            for (const std::vector<int>& b : islands[1])
                best = std::min(best, std::abs(a[0] - b[0]) + std::abs(a[1] - b[1]) - 1);
        return best;
    }

private:
    void fill(std::vector<std::vector<int>>& g, int r, int c, std::vector<std::vector<int>>& cells) {
        if (r < 0 || c < 0 || r == std::ssize(g) || c == std::ssize(g) || g[r][c] != 1) return;
        g[r][c] = 2;
        cells.push_back({r, c});
        fill(g, r + 1, c, cells);
        fill(g, r - 1, c, cells);
        fill(g, r, c + 1, cells);
        fill(g, r, c - 1, cells);
    }
};
""",
            tc='exp',
            sc='n2',
            trace=r"""
function run(g) {
  const w = g.map(r => r.slice()), isl = []; g.forEach((r, i) => r.forEach((_, j) => { if (w[i][j] === 1) { const l = []; (function f(a, b) { if (w[a]?.[b] !== 1) return; w[a][b] = 2; l.push([a, b]); f(a + 1, b); f(a - 1, b); f(a, b + 1); f(a, b - 1); })(i, j); isl.push(l); } }));
  const hl = {}; isl.forEach((l, k) => l.forEach(c => (hl[c] = k ? 'alt' : 'sel'))); A.step(`The islands have ${isl[0].length} and ${isl[1].length} cells.`, A.grid('grid', g, { hl })); let best = Infinity;
  for (const a of isl[0]) for (const b of isl[1]) { const d = Math.abs(a[0] - b[0]) + Math.abs(a[1] - b[1]) - 1; best = Math.min(best, d); A.step(`(${a}) to (${b}) needs ${d} flips. Best: ${best}.`, A.grid('grid', g, { hl: { ...hl, [a]: 'cur', [b]: 'cur' } }), A.vars({ best })); }
  A.step(`The shortest bridge needs ${best}.`, A.text('Result', best, 'ok'));
}
A.scenario('Diagonal islands', '3 × 3', () => run([[0, 1, 0], [0, 0, 0], [0, 0, 1]]));
A.scenario('Longer gap', '4 × 4', () => run([[1, 0, 0, 0], [0, 0, 0, 0], [0, 0, 1, 0], [0, 0, 1, 1]]));
""",
        ),
        dict(
            name='DFS one island, BFS outward',
            idea='Mark one island with a flood fill, then expand it one ring of water at a time until it touches the other.',
            approach=r"""
**Grow the island.** Find any land cell and flood its island, recoloring it to 2 and queueing every cell. Then run a BFS from all of them together: each
level steps onto one more ring of water. The first time a step reaches a `1`, the number of completed rings is the bridge length.

* Time: **O(n²)** — each cell is queued at most once.
* Space: **O(n²)** — the queue.
""",
            code=r"""
class ShortestBridge {
    inline static const std::vector<int> D = {0, 1, 0, -1, 0};

public:
    int shortestBridge(const std::vector<std::vector<int>>& grid) {
        int n = std::ssize(grid);
        std::vector<std::vector<int>> g(n);
        for (int i = 0; i < n; ++i) g[i] = grid[i];
        std::deque<std::vector<int>> queue;
        for (int i = 0; i < n * n && queue.empty(); ++i)
            if (g[i / n][i % n] == 1) fill(g, i / n, i % n, queue);
        for (int flips = 0;; ++flips) {
            for (int k = std::ssize(queue); k > 0; --k) {
                std::vector<int> c = std::move(queue.front());
                queue.pop_front();
                for (int d = 0; d < 4; ++d) {
                    int r = c[0] + D[d], q = c[1] + D[d + 1];
                    if (r < 0 || q < 0 || r == n || q == n || g[r][q] == 2) continue;
                    if (g[r][q] == 1) return flips;
                    g[r][q] = 2;
                    queue.push_back({r, q});
                }
            }
        }
    }

private:
    void fill(std::vector<std::vector<int>>& g, int r, int c, std::deque<std::vector<int>>& queue) {
        if (r < 0 || c < 0 || r == std::ssize(g) || c == std::ssize(g) || g[r][c] != 1) return;
        g[r][c] = 2;
        queue.push_back({r, c});
        for (int d = 0; d < 4; ++d) fill(g, r + D[d], c + D[d + 1], queue);
    }
};
""",
            trace=r"""
function run(g) {
  g = g.map(r => r.slice()); const n = g.length, hl = {}, q = []; const V = () => A.grid('grid', g, { hl });
  A.step('Two islands of 1s are separated by water.', V());
  outer: for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) if (g[i][j]) { const f = (r, c) => { if (g[r]?.[c] !== 1) return; g[r][c] = 2; hl[`${r},${c}`] = 'sel'; q.push([r, c]); f(r + 1, c); f(r - 1, c); f(r, c + 1); f(r, c - 1); }; f(i, j); break outer; }
  A.step(`Flood the first island (${q.length} cells) and mark it 2.`, V());
  let level = q;
  for (let flips = 0; ; flips++) { const next = []; for (const [r, c] of level) for (const [a, b] of [[r + 1, c], [r - 1, c], [r, c + 1], [r, c - 1]]) { const v = g[a]?.[b]; if (v === undefined || v === 2) continue; if (v === 1) { hl[`${a},${b}`] = 'ok'; A.step(`The next ring touches the other island after ${flips} flip${flips === 1 ? '' : 's'}.`, V(), A.text('Result', flips, 'ok')); return; } g[a][b] = 2; hl[`${a},${b}`] = 'cur'; next.push([a, b]); } A.step(`Expand by one ring: ${next.length} water cells are ${flips + 1} away.`, V(), A.vars({ flips: flips + 1 })); level = next; }
}
A.scenario('Diagonal islands', '3 × 3', () => run([[0, 1, 0], [0, 0, 0], [0, 0, 1]]));
A.scenario('Longer gap', '4 × 4', () => run([[1, 0, 0, 0], [0, 0, 0, 0], [0, 0, 1, 0], [0, 0, 1, 1]]));
""",
        ),
    ],
)
