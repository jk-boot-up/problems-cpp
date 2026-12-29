"""827. Making A Large Island"""

PROBLEM = dict(
    num=827,
    slug='making-a-large-island',
    title='Making A Large Island',
    diff='Hard',
    topic='Matrix',
    spec=r"""
In an `n x n` grid of 0s and 1s you may change at most one `0` to `1`. Return the size of the largest island (4-directional) you can get.

**Example**
```
[[1,0],[0,1]] → 3
[[1,1],[1,0]] → 4
[[1,1],[1,1]] → 4
```

**Constraints**
* `1 <= n <= 500`
""",
    test=r"""
static MakingALargeIsland solution;

TEST(examples) {
    expectEqual(3, solution.largestIsland({{1, 0}, {0, 1}}));
    expectEqual(4, solution.largestIsland({{1, 1}, {1, 0}}));
    expectEqual(4, solution.largestIsland({{1, 1}, {1, 1}}));
    expectEqual(1, solution.largestIsland({{0}}));
    expectEqual(6, solution.largestIsland({{1, 1, 0}, {1, 0, 1}, {0, 1, 0}}));
}
""",
    versions=[
        dict(
            name='Flip each zero and flood',
            idea='For every 0, set it to 1 and measure the island that contains it from scratch.',
            approach=r"""
**Brute force.** Flipping a cell only changes the island that contains it, so flood from the flipped cell and count. Repeat for every zero.

* Time: **O(n^4)** — up to n² floods of up to n² cells.
* Space: **O(n²)** — visited marks.
""",
            code=r"""
class MakingALargeIsland {
public:
    int largestIsland(std::vector<std::vector<int>> grid) {
        int n = std::ssize(grid), best = 0;
        bool full = true;
        for (int r = 0; r < n; ++r) {
            for (int c = 0; c < n; ++c) {
                if (grid[r][c] == 1) continue;
                full = false;
                grid[r][c] = 1;
                std::vector<std::vector<bool>> seen(n, std::vector<bool>(n));
                best = std::max(best, count(grid, r, c, seen));
                grid[r][c] = 0;
            }
        }
        return full ? n * n : best;
    }

private:
    int count(const std::vector<std::vector<int>>& g, int r, int c, std::vector<std::vector<bool>>& seen) {
        if (r < 0 || c < 0 || r == std::ssize(g) || c == std::ssize(g) || g[r][c] == 0 || seen[r][c]) return 0;
        seen[r][c] = true;
        return 1 + count(g, r + 1, c, seen) + count(g, r - 1, c, seen) + count(g, r, c + 1, seen) +
               count(g, r, c - 1, seen);
    }
};
""",
            tc='exp',
            sc='n2',
            trace=r"""
function run(g) {
  let best = 0; A.step('Try flipping each 0 in turn.', A.grid('grid', g));
  g.forEach((r, i) => r.forEach((v, j) => { if (v) return; const h = g.map(x => x.slice()), hl = {}; h[i][j] = 1; const f = (a, b) => !h[a]?.[b] || hl[`${a},${b}`] ? 0 : (hl[`${a},${b}`] = 'sel', 1 + f(a + 1, b) + f(a - 1, b) + f(a, b + 1) + f(a, b - 1)), c = f(i, j); hl[`${i},${j}`] = 'cur'; best = Math.max(best, c); A.step(`Flip (${i},${j}) and flood from it: ${c} cells.`, A.grid('grid', h, { hl }), A.vars({ best })); }));
  A.step(`Best: ${best}.`, A.text('Result', best, 'ok'));
}
A.scenario('Join two islands', '2 × 2', () => run([[1, 0], [0, 1]]));
A.scenario('Three islands', '3 × 3', () => run([[1, 1, 0], [1, 0, 1], [0, 1, 0]]));
""",
        ),
        dict(
            name='Label islands, then test each zero',
            idea='Give every island an id and a size; flipping a 0 joins the distinct islands around it.',
            approach=r"""
**Precompute sizes.** Flood each island once, writing an id (2, 3, …) into its cells and storing its size. For each `0`, look at its four neighbours, add the
sizes of the *different* ids found, plus one for the flipped cell. If there is no `0`, the whole grid is the answer.

* Time: **O(n²)** — each cell is flooded once and checked once.
* Space: **O(n²)** — ids and recursion.
""",
            code=r"""
class MakingALargeIsland {
public:
    int largestIsland(const std::vector<std::vector<int>>& grid) {
        int n = std::ssize(grid), best = 0;
        std::vector<std::vector<int>> g(n);
        for (int i = 0; i < n; ++i) g[i] = grid[i];
        std::vector<int> size = {0, 0};  // ids start at 2
        for (int r = 0; r < n; ++r) {
            for (int c = 0; c < n; ++c) {
                if (g[r][c] == 1) {
                    size.push_back(fill(g, r, c, static_cast<int>(size.size())));
                    best = std::max(best, size.back());
                }
            }
        }
        std::vector<int> d = {0, 1, 0, -1, 0};
        for (int r = 0; r < n; ++r) {
            for (int c = 0; c < n; ++c) {
                if (g[r][c] != 0) continue;
                int total = 1;
                std::vector<int> ids(4);
                for (int k = 0; k < 4; ++k) {
                    int a = r + d[k], b = c + d[k + 1];
                    int id = a < 0 || b < 0 || a == n || b == n ? 0 : g[a][b];
                    bool counted = false;
                    for (int j = 0; j < k; ++j) counted |= ids[j] == id;
                    ids[k] = id;
                    if (!counted) total += size[id];
                }
                best = std::max(best, total);
            }
        }
        return best;
    }

private:
    int fill(std::vector<std::vector<int>>& g, int r, int c, int id) {
        if (r < 0 || c < 0 || r == std::ssize(g) || c == std::ssize(g) || g[r][c] != 1) return 0;
        g[r][c] = id;
        return 1 + fill(g, r + 1, c, id) + fill(g, r - 1, c, id) + fill(g, r, c + 1, id) + fill(g, r, c - 1, id);
    }
};
""",
            trace=r"""
function run(g0) {
  const g = g0.map(r => r.slice()), n = g.length, size = { }, col = ['sel', 'alt', 'ok', 'cur']; let id = 2; const base = () => Object.fromEntries(g.flatMap((r, i) => r.map((v, j) => [`${i},${j}`, v > 1 ? col[v % 4] : '']))); let best = 0;
  A.step('Find the islands first.', A.grid('grid', g));
  for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) if (g[i][j] === 1) { const f = (r, c) => g[r]?.[c] === 1 ? (g[r][c] = id, 1 + f(r + 1, c) + f(r - 1, c) + f(r, c + 1) + f(r, c - 1)) : 0; size[id] = f(i, j); best = Math.max(best, size[id]); A.step(`Island ${id} has ${size[id]} cell${size[id] === 1 ? '' : 's'}.`, A.grid('grid with ids', g, { hl: base() }), A.map('size of id', size)); id++; }
  for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) if (!g[i][j]) { const ids = [...new Set([[i + 1, j], [i - 1, j], [i, j + 1], [i, j - 1]].map(([a, b]) => g[a]?.[b]).filter(x => x))], t = 1 + ids.reduce((s, x) => s + size[x], 0); best = Math.max(best, t); A.step(`Flip (${i},${j}): it joins ${ids.length ? 'island ' + ids.join(' and ') : 'nothing'}, total ${t}.`, A.grid('grid with ids', g, { hl: { ...base(), [`${i},${j}`]: 'cur' } }), A.vars({ best })); }
  A.step(`The largest possible island has ${best} cells.`, A.text('Result', best, 'ok'));
}
A.scenario('Join two islands', '2 × 2', () => run([[1, 0], [0, 1]]));
A.scenario('Three islands', '3 × 3', () => run([[1, 1, 0], [1, 0, 1], [0, 1, 0]]));
""",
        ),
    ],
)
