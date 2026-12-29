"""1219. Path with Maximum Gold"""

PROBLEM = dict(
    num=1219,
    slug='path-with-maximum-gold',
    title='Path with Maximum Gold',
    diff='Medium',
    topic='Backtracking',
    spec=r"""
Each grid cell holds some gold (0 means empty). You may start and stop at any cell with gold, move up/down/left/right, never visit a
cell twice and never enter an empty cell. Return the most gold you can collect.

**Example**
```
[[0,6,0],[5,8,7],[0,9,0]] → 24   (9 → 8 → 7)
[[1,0,7],[2,0,6],[3,4,5],[0,3,0],[9,0,20]] → 28
```

**Constraints**
* `1 <= m, n <= 15`, at most 25 cells contain gold
""",
    test=r"""
static PathWithMaximumGold solution;

TEST(examples) {
    expectEqual(24, solution.getMaximumGold({{0, 6, 0}, {5, 8, 7}, {0, 9, 0}}));
    expectEqual(28, solution.getMaximumGold({{1, 0, 7}, {2, 0, 6}, {3, 4, 5}, {0, 3, 0}, {9, 0, 20}}));
    expectEqual(0, solution.getMaximumGold({{0}}));
}

TEST(gridIsRestored) {
    std::vector<std::vector<int>> g = {{0, 6, 0}, {5, 8, 7}, {0, 9, 0}};
    solution.getMaximumGold(g);
    expectEqual({{0, 6, 0}, {5, 8, 7}, {0, 9, 0}}, g);
}
""",
    versions=[
        dict(
            name='Backtracking from every cell',
            idea='Start a backtracking walk from every gold cell, temporarily emptying cells on the current path.',
            approach=r"""
**DFS with undo.** From a cell, take its gold, set it to 0 so the path cannot reuse it, try the four neighbours, then restore it. Run this
from every gold cell and keep the best total.

* Time: **O(k · 3ᵏ)** — `k <= 25` gold cells; after the first move each step has at most 3 new directions.
* Space: **O(k)** — recursion depth.
""",
            code=r"""
class PathWithMaximumGold {
public:
    int getMaximumGold(std::vector<std::vector<int>>& grid) {
        int best = 0;
        for (int r = 0; r < std::ssize(grid); ++r)
            for (int c = 0; c < std::ssize(grid[0]); ++c)
                if (grid[r][c] > 0) best = std::max(best, dfs(grid, r, c));
        return best;
    }

private:
    int dfs(std::vector<std::vector<int>>& g, int r, int c) {
        if (r < 0 || c < 0 || r >= std::ssize(g) || c >= std::ssize(g[0]) || g[r][c] == 0) return 0;
        int gold = g[r][c];
        g[r][c] = 0;
        int more = std::max(std::max(dfs(g, r + 1, c), dfs(g, r - 1, c)), std::max(dfs(g, r, c + 1), dfs(g, r, c - 1)));
        g[r][c] = gold;
        return gold + more;
    }
};
""",
            test=r"""
static PathWithMaximumGold solution;

TEST(examples) {
    expectEqual(24, solution.getMaximumGold(lvalue(std::vector<std::vector<int>>{{0, 6, 0}, {5, 8, 7}, {0, 9, 0}})));
    expectEqual(28, solution.getMaximumGold(
                        lvalue(std::vector<std::vector<int>>{{1, 0, 7}, {2, 0, 6}, {3, 4, 5}, {0, 3, 0}, {9, 0, 20}})));
    expectEqual(0, solution.getMaximumGold(lvalue(std::vector<std::vector<int>>{{0}})));
}

TEST(gridIsRestored) {
    std::vector<std::vector<int>> g = {{0, 6, 0}, {5, 8, 7}, {0, 9, 0}};
    solution.getMaximumGold(g);
    expectEqual({{0, 6, 0}, {5, 8, 7}, {0, 9, 0}}, g);
}
""",
            trace=r"""
function run(g) {
  const m = g.length, n = g[0].length; let best = 0, bestPath = [];
  A.step('Try every gold cell as a start. A path may not revisit cells or step on empty ones.', A.grid('gold', g));
  for (let r = 0; r < m; r++) for (let c = 0; c < n; c++) {
    if (!g[r][c]) continue;
    let local = 0, localPath = [];
    (function dfs(a, b, sum, path) {
      if (a < 0 || b < 0 || a >= m || b >= n || !g[a][b] || path.some(([x, y]) => x === a && y === b)) return;
      const p = [...path, [a, b]], s = sum + g[a][b];
      if (s > local) { local = s; localPath = p; }
      [[1, 0], [-1, 0], [0, 1], [0, -1]].forEach(([dr, dc]) => dfs(a + dr, b + dc, s, p));
    })(r, c, 0, []);
    const better = local > best; if (better) { best = local; bestPath = localPath; }
    A.step(`Starting at (${r},${c}): the best path collects ${local}${better ? ', the best so far' : ''}.`, A.grid('gold', g, { hl: Object.fromEntries(localPath.map(([a, b], i) => [`${a},${b}`, i === 0 ? 'cur' : better ? 'ok' : 'alt'])) }), A.vars({ best }));
  }
  A.step(`Most gold: ${best} along ${bestPath.map(([a, b]) => g[a][b]).join(' → ')}.`, A.grid('gold', g, { hl: Object.fromEntries(bestPath.map(([a, b]) => [`${a},${b}`, 'ok'])) }), A.text('Result', best, 'ok'));
}
A.scenario('Example', '[[0,6,0],[5,8,7],[0,9,0]]', () => run([[0, 6, 0], [5, 8, 7], [0, 9, 0]]));
""",
        ),
        dict(
            name='Remember sets of visited cells',
            idea='The best continuation depends only on the cell and the set of used cells.',
            approach=r"""
**Bitmask with memory.** Each cell with gold gets a number, so a set of cells is a bit pattern. Different ways can lead to the same cell with the same set; the rest is then computed only once. This needs much memory, but helps for large areas.

* Time: **O(k · 2ᵏ)** — for `k` cells with gold; at most one computation per cell and set.
* Space: **O(k · 2ᵏ)** — the memory.
""",
            code=r"""
class PathWithMaximumGold {
    std::vector<std::vector<int>> number;
    MyHashMap<int, int> memo;

public:
    int getMaximumGold(const std::vector<std::vector<int>>& grid) {
        number = std::vector<std::vector<int>>(grid.size(), std::vector<int>(grid[0].size()));
        memo = {};
        int k = 0, best = 0;
        for (int r = 0; r < std::ssize(grid); ++r)
            for (int c = 0; c < std::ssize(grid[0]); ++c)
                if (grid[r][c] > 0) number[r][c] = k++;
        for (int r = 0; r < std::ssize(grid); ++r)
            for (int c = 0; c < std::ssize(grid[0]); ++c) best = std::max(best, collect(grid, r, c, 0));
        return best;
    }

private:
    int collect(const std::vector<std::vector<int>>& grid, int r, int c, int used) {
        if (r < 0 || c < 0 || r == std::ssize(grid) || c == std::ssize(grid[0]) || grid[r][c] == 0) return 0;
        int bit = 1 << number[r][c];
        if ((used & bit) != 0) return 0;
        int key = used * 32 + number[r][c];
        std::optional<int> known = memo.get(key);
        if (known.has_value()) return *known;
        int now = used | bit;
        int best = std::max(std::max(collect(grid, r + 1, c, now), collect(grid, r - 1, c, now)),
                            std::max(collect(grid, r, c + 1, now), collect(grid, r, c - 1, now)));
        memo[key] = grid[r][c] + best;
        return grid[r][c] + best;
    }
};
""",
            tc='exp',
            sc='exp',
            trace=r"""
function run(G) {
  const N = {}, M = new Map(); let k = 0, b = 0, h = 0; G.forEach((q, r) => q.forEach((x, c) => { if (x) N[`${r},${c}`] = k++; })); A.step(`${k} cells contain gold and get a bit each.`, A.grid('grid', G), A.grid('bit', G.map((q, r) => q.map((x, c) => (x ? N[`${r},${c}`] : ''))))); const f = (r, c, u) => { const p = `${r},${c}`; if (!G[r]?.[c] || u & (1 << N[p])) return 0; const K = `${u.toString(2).padStart(k, '0')} ${N[p]}`; const H = {}; for (const q in N) if (u & (1 << N[q])) H[q] = 'sel'; if (M.has(K)) { h++; A.step(`Cell ${G[r][c]} with the same used cells is known: ${M.get(K)}.`, A.grid('grid', G, { hl: { ...H, [p]: 'alt' } }), A.vars({ stored: M.size, reused: h })); return M.get(K); } const v = G[r][c] + Math.max(f(r + 1, c, u | (1 << N[p])), f(r - 1, c, u | (1 << N[p])), f(r, c + 1, u | (1 << N[p])), f(r, c - 1, u | (1 << N[p]))); M.set(K, v); A.step(`From ${G[r][c]}, at most ${v} can still be collected.`, A.grid('grid', G, { hl: { ...H, [p]: 'cur' } }), A.vars({ stored: M.size, reused: h })); return v; }; G.forEach((q, r) => q.forEach((x, c) => (b = Math.max(b, f(r, c, 0))))); A.step(`${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Square of cells', '[[1,2],[4,3]]', () => run([[1, 2], [4, 3]]));
A.scenario('Cross', '[[0,6,0],[5,8,7],[0,9,0]]', () => run([[0, 6, 0], [5, 8, 7], [0, 9, 0]]));
""",
        ),
    ],
)
