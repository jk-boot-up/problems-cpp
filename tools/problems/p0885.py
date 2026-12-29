"""885. Spiral Matrix III"""

PROBLEM = dict(
    num=885,
    slug='spiral-matrix-iii',
    title='Spiral Matrix III',
    diff='Medium',
    topic='Simulation',
    spec=r"""
Start at `(rStart, cStart)` in a grid, facing east, and walk in a clockwise spiral, also outside the grid. Return all cells of the grid in the order in which they are visited.

**Example**
```
rows = 1, cols = 4, start (0,0) → [[0,0],[0,1],[0,2],[0,3]]
```

**Constraints**
* `1 <= rows, cols <= 100`
""",
    test=r"""
static SpiralWalk solution;

TEST(examples) {
    expectEqual({{0, 0}, {0, 1}, {0, 2}, {0, 3}}, solution.spiralMatrixIII(1, 4, 0, 0));
    expectEqual({{0, 0}}, solution.spiralMatrixIII(1, 1, 0, 0));
    expectEqual({{1, 1}, {1, 2}, {2, 2}, {2, 1}, {2, 0}, {1, 0}, {0, 0}, {0, 1}, {0, 2}},
                solution.spiralMatrixIII(3, 3, 1, 1));
    expectEqual(30, std::ssize(solution.spiralMatrixIII(5, 6, 1, 4)));
    expectEqual({0, 0}, solution.spiralMatrixIII(5, 6, 1, 4)[29]);
}
""",
    versions=[
        dict(
            name='Number the cells by a formula',
            idea='Compute the place of each cell in the endless spiral and sort by it.',
            approach=r"""
**Rings around the start.** A cell with the offset `(dr, dc)` lies in ring `k = max(|dr|, |dc|)`. The inner rings hold `(2k - 1)²` cells. Within ring `k`, the way goes down the right side, along the bottom, up the left side and along the top; each side has `2k` cells. This gives a unique number for each cell. Sorting the cells of the grid by this number gives the order, without walking outside.

* Time: **O(rows · cols · log(rows · cols))** — sorting all cells.
* Space: **O(rows · cols)** — the sorted list of cells.
""",
            code=r"""
class SpiralWalk {
public:
    std::vector<std::vector<int>> spiralMatrixIII(int rows, int cols, int rStart, int cStart) {
        std::vector<std::vector<int>> cells(rows * cols);
        for (int i = 0; i < std::ssize(cells); ++i) cells[i] = {i / cols, i % cols};
        std::stable_sort(cells.begin(), cells.end(), [&](const std::vector<int>& a, const std::vector<int>& b) {
            return number(a[0] - rStart, a[1] - cStart) < number(b[0] - rStart, b[1] - cStart);
        });
        return cells;
    }

private:
    int number(int dr, int dc) {
        int k = std::max(std::abs(dr), std::abs(dc));
        if (k == 0) return 0;
        int inner = (2 * k - 1) * (2 * k - 1);
        if (dc == k && dr > -k) return inner + dr + k - 1;
        if (dr == k) return inner + 2 * k - 1 + k - dc;
        if (dc == -k) return inner + 4 * k - 1 + k - dr;
        return inner + 6 * k - 1 + dc + k;
    }
};
""",
            tc='n2',
            sc='n2',
            trace=r"""
function run(R, C, r, c) {
  const num = (y, x) => { const k = Math.max(Math.abs(y), Math.abs(x)); if (!k) return 0; const s = (2 * k - 1) ** 2; return x === k && y > -k ? s + y + k - 1 : y === k ? s + 3 * k - 1 - x : x === -k ? s + 5 * k - 1 - y : s + 7 * k - 1 + x; }; const K = [...Array(R)].map((_, i) => [...Array(C)].map((_, j) => Math.max(Math.abs(i - r), Math.abs(j - c)))), G = K.map(q => q.map(() => '')); A.step('Each cell belongs to a ring around the start.', A.grid('ring', K, { hl: { [`${r},${c}`]: 'cur' } })); for (let k = 0; k <= Math.max(...K.flat()); k++) { const h = {}; K.forEach((q, i) => q.forEach((x, j) => { if (x === k) { G[i][j] = num(i - r, j - c); h[`${i},${j}`] = 'ok'; } })); A.step(k ? `Ring ${k} begins with the number ${(2 * k - 1) ** 2}.` : 'The start has the number 0.', A.grid('number in the endless spiral', G, { hl: h })); } const L = G.flatMap((q, i) => q.map((x, j) => [x, i, j])).sort((a, b) => a[0] - b[0]); A.step('Missing numbers belong to cells outside the grid. Sort the rest.', A.arr('sorted numbers', L.map(x => x[0]))); const O = G.map(q => q.slice()); L.forEach(([, i, j], n) => (O[i][j] = n + 1)); A.step(`All ${L.length} cells in their order.`, A.grid('Result', O));
}
A.scenario('Start in the middle', '3 × 3', () => run(3, 3, 1, 1));
A.scenario('Start near the border', '3 × 4', () => run(3, 4, 0, 3));
""",
        ),
        dict(
            name='Walk the full spiral',
            idea='Sides of the lengths 1, 1, 2, 2, 3, 3, …; cells outside the grid are walked but not recorded.',
            approach=r"""
**Turn after each side.** After every second side, the length grows by 1. Clockwise, the direction `(dr, dc)` becomes `(dc, -dr)`. Stop when all cells are recorded; at that time the spiral is at most about twice as wide as the longer side of the grid.

* Time: **O(max(rows, cols)²)** — cells of the spiral.
* Space: **O(1)** — besides the result.
""",
            code=r"""
class SpiralWalk {
public:
    std::vector<std::vector<int>> spiralMatrixIII(int rows, int cols, int rStart, int cStart) {
        std::vector<std::vector<int>> out(rows * cols);
        int r = rStart, c = cStart, dr = 0, dc = 1, found = 0;
        out[found++] = {r, c};
        for (int side = 0; found < std::ssize(out); ++side) {
            for (int step = 0; step < side / 2 + 1; ++step) {
                r += dr;
                c += dc;
                if (r >= 0 && r < rows && c >= 0 && c < cols) out[found++] = {r, c};
            }
            int t = dr;
            dr = dc;
            dc = -t;
        }
        return out;
    }
};
""",
            trace=r"""
function run(R, C, r, c) {
  const G = [...Array(R)].map(() => new Array(C).fill('')); let n = 1, d = [0, 1]; const W = { '0,1': 'east', '1,0': 'south', '0,-1': 'west', '-1,0': 'north' }; G[r][c] = 1; A.step('Record the start as cell 1.', A.grid('order', G, { hl: { [`${r},${c}`]: 'cur' } })); for (let s = 0; n < R * C; s++) { const h = {}, l = (s >> 1) + 1; let k = 0; for (let i = 0; i < l; i++) { r += d[0]; c += d[1]; if (G[r]?.[c] !== undefined) { G[r][c] = ++n; k++; h[`${r},${c}`] = 'ok'; } } A.step(`${l} step${l > 1 ? 's' : ''} ${W[d.join()]}: ${k === l ? (k > 1 ? 'all in the grid' : 'in the grid') : `${k} in the grid, ${l - k} outside`}.`, A.grid('order', G, { hl: h }), A.vars({ row: r, column: c, recorded: n })); d = [d[1], -d[0] + 0]; } A.step(`All ${n} cells are recorded.`, A.grid('Result', G));
}
A.scenario('Start in the middle', '3 × 3', () => run(3, 3, 1, 1));
A.scenario('Start near the border', '3 × 4', () => run(3, 4, 0, 3));
""",
        ),
    ],
)
