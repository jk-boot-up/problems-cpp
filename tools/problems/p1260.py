"""1260. Shift 2D Grid"""

PROBLEM = dict(
    num=1260,
    slug='shift-2d-grid',
    title='Shift 2D Grid',
    diff='Easy',
    topic='Matrix',
    spec=r"""
One shift moves every element one place right in row-major order, with the last element wrapping to the top-left. Return the grid after `k`
shifts.

**Example**
```
grid = [[1,2,3],[4,5,6],[7,8,9]], k = 1 → [[9,1,2],[3,4,5],[6,7,8]]
```

**Constraints**
* `1 <= m, n <= 50`; `0 <= k <= 100`
""",
    test=r"""
static Shift2DGrid solution;

TEST(examples) {
    expectEqual({{9, 1, 2}, {3, 4, 5}, {6, 7, 8}}, solution.shiftGrid({{1, 2, 3}, {4, 5, 6}, {7, 8, 9}}, 1));
    expectEqual({{1, 2, 3}, {4, 5, 6}, {7, 8, 9}}, solution.shiftGrid({{1, 2, 3}, {4, 5, 6}, {7, 8, 9}}, 9));
}
""",
    versions=[
        dict(
            name='Shift step by step',
            idea='Move all numbers by one place and repeat this k times.',
            approach=r"""
**Direct simulation.** Carry one number along: put it into the next cell and take the old number from there. The number of the last cell begins the next round at the first cell.

* Time: **O(k · m · n)** — one pass per shift.
* Space: **O(1)** — in place, besides the result.
""",
            code=r"""
class Shift2DGrid {
public:
    std::vector<std::vector<int>> shiftGrid(std::vector<std::vector<int>> grid, int k) {
        int m = std::ssize(grid), n = std::ssize(grid[0]);
        while (k-- > 0) {
            int carried = grid[m - 1][n - 1];
            for (std::vector<int>& row : grid) {
                for (int c = 0; c < n; ++c) {
                    int old = row[c];
                    row[c] = carried;
                    carried = old;
                }
            }
        }
        std::vector<std::vector<int>> out;
        for (const std::vector<int>& row : grid) out.push_back(row);
        return out;
    }
};
""",
            tc='n3',
            sc='1',
            trace=r"""
function run(G, k) {
  G = G.map(r => r.slice()); const m = G.length, n = G[0].length; A.step(`Shift ${k} time${k > 1 ? 's' : ''}.`, A.grid('grid', G)); for (let s = 1; s <= k; s++) { let x = G[m - 1][n - 1]; A.step(`Shift ${s}: ${x} leaves the last cell and goes to the first one.`, A.grid('grid', G, { hl: { [`${m - 1},${n - 1}`]: 'cur' } })); for (let r = 0; r < m; r++) { for (let c = 0; c < n; c++) [G[r][c], x] = [x, G[r][c]]; A.step(r < m - 1 ? `Row ${r} is shifted, ${x} goes on to the next row.` : `Row ${r} is shifted.`, A.grid('grid', G, { hl: Object.fromEntries(G[r].map((_, c) => [`${r},${c}`, 'ok'])) })); } } A.step('Done.', A.grid('Result', G));
}
A.scenario('Two shifts', '3 × 3 grid, k = 2', () => run([[1, 2, 3], [4, 5, 6], [7, 8, 9]], 2));
A.scenario('One shift', '2 × 3 grid, k = 1', () => run([[1, 2, 3], [4, 5, 6]], 1));
""",
        ),
        dict(
            name='Flat index rotation',
            idea='Treat the grid as one flat list of m·n cells and rotate it right by k.',
            approach=r"""
**Index arithmetic.** Cell number `i` (row-major) moves to `(i + k) mod (m·n)`.

* Time: **O(m·n)** — each cell once.
* Space: **O(m·n)** — the output grid.
""",
            code=r"""
class Shift2DGrid {
public:
    std::vector<std::vector<int>> shiftGrid(const std::vector<std::vector<int>>& grid, int k) {
        int m = std::ssize(grid), n = std::ssize(grid[0]), total = m * n;
        std::vector<int> flat(total);
        for (int i = 0; i < total; ++i) flat[(i + k) % total] = grid[i / n][i % n];
        std::vector<std::vector<int>> out;
        for (int r = 0; r < m; ++r) out.push_back(std::vector<int>(flat.begin() + (r * n), flat.begin() + (r * n + n)));
        return out;
    }
};
""",
            trace=r"""
function run(g, k) {
  const m = g.length, n = g[0].length, t = m * n, out = [...Array(m)].map(() => new Array(n).fill(''));
  A.step(`Read the grid row by row as one list of ${t} cells. Each cell moves ${k} places forward, wrapping around.`, A.grid('grid', g), A.grid('shifted', out));
  for (let i = 0; i < t; i++) { const j = (i + k) % t; out[Math.floor(j / n)][j % n] = g[Math.floor(i / n)][i % n]; A.step(`Cell #${i} (${g[Math.floor(i / n)][i % n]}) moves to #${j}.`, A.grid('grid', g, { hl: { [`${Math.floor(i / n)},${i % n}`]: 'cur' } }), A.grid('shifted', out, { hl: { [`${Math.floor(j / n)},${j % n}`]: 'ok' } })); }
}
A.scenario('k = 2', '3 × 3 grid', () => run([[1, 2, 3], [4, 5, 6], [7, 8, 9]], 2));
""",
        ),
    ],
)
