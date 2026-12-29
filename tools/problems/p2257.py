"""2257. Count Unguarded Cells in the Grid"""

PROBLEM = dict(
    num=2257,
    slug='count-unguarded-cells-in-the-grid',
    title='Count Unguarded Cells in the Grid',
    diff='Medium',
    topic='Matrix',
    spec=r"""
In an `m × n` grid, guards see in all four directions until a wall or another guard blocks the view. Return how many empty cells no guard can see.

**Example**
```
m = 4, n = 6, guards = [[0,0],[1,1],[2,3]], walls = [[0,1],[2,2],[1,4]] → 7
m = 3, n = 3, guards = [[1,1]], walls = [[0,1],[1,0],[2,1],[1,2]]       → 4
```

**Constraints**
* `2 <= m * n <= 10^5`
""",
    test=r"""
static CountUnguarded solution;

TEST(examples) {
    expectEqual(7, solution.countUnguarded(4, 6, {{0, 0}, {1, 1}, {2, 3}}, {{0, 1}, {2, 2}, {1, 4}}));
    expectEqual(4, solution.countUnguarded(3, 3, {{1, 1}}, {{0, 1}, {1, 0}, {2, 1}, {1, 2}}));
    expectEqual(0, solution.countUnguarded(1, 3, {{0, 1}}, {}));
}
""",
    versions=[
        dict(
            name='Rays from every guard',
            idea='Mark the cells each guard sees until something blocks the view.',
            approach=r"""
**Simulation.** Walk from each guard in four directions and stop at walls and guards. A cell can be crossed by at most two guards per axis, since guards block each other, so this is linear as well.

* Time: **O(m · n)** — each cell is crossed at most four times.
* Space: **O(m · n)** — the grid.
""",
            code=r"""
class CountUnguarded {
public:
    int countUnguarded(int m, int n, const std::vector<std::vector<int>>& guards,
                       const std::vector<std::vector<int>>& walls) {
        std::vector<std::string> grid(m, std::string(n, '\0'));
        for (const std::vector<int>& g : guards) grid[g[0]][g[1]] = 'G';
        for (const std::vector<int>& w : walls) grid[w[0]][w[1]] = 'W';
        int free = m * n - std::ssize(guards) - std::ssize(walls);
        std::vector<std::vector<int>> directions = {{0, 1}, {0, -1}, {1, 0}, {-1, 0}};
        for (const std::vector<int>& g : guards) {
            for (const std::vector<int>& d : directions) {
                for (int r = g[0] + d[0], c = g[1] + d[1]; r >= 0 && c >= 0 && r < m && c < n; r += d[0], c += d[1]) {
                    if (grid[r][c] == 'G' || grid[r][c] == 'W') break;
                    if (grid[r][c] == 0) --free;
                    grid[r][c] = 's';
                }
            }
        }
        return free;
    }
};
""",
            tc='n2',
            sc='n2',
            trace=r"""
function run(m, n, G, W) {
  const g = [...Array(m)].map(() => new Array(n).fill('')); G.forEach(([r, c]) => (g[r][c] = 'G')); W.forEach(([r, c]) => (g[r][c] = '■')); const S = {}; let f = m * n - G.length - W.length; A.step('Follow the view of each guard.', A.grid('grid (G guard, ■ wall)', g), A.vars({ unseen: f })); for (const [a, b] of G) { const h = {}; for (const [x, y] of [[0, 1], [0, -1], [1, 0], [-1, 0]]) for (let r = a + x, c = b + y; r >= 0 && c >= 0 && r < m && c < n && !g[r][c]; r += x, c += y) { if (!S[`${r},${c}`]) f--; S[`${r},${c}`] = 'sel'; h[`${r},${c}`] = 'bad'; } A.step(`The guard at (${a}, ${b}) sees ${Object.keys(h).length} cell${Object.keys(h).length === 1 ? '' : 's'}.`, A.grid('grid (G guard, ■ wall)', g, { hl: { ...S, ...h, [`${a},${b}`]: 'cur' } }), A.vars({ unseen: f })); } A.step(`${f} empty cells are not seen.`, A.text('Result', f, 'ok'));
}
A.scenario('Three guards', '4 × 6', () => run(4, 6, [[0, 0], [1, 1], [2, 3]], [[0, 1], [2, 2], [1, 4]]));
""",
        ),
        dict(
            name='Sweep rows and columns',
            idea='Carry the information "a guard is looking" along each row and column in both directions.',
            approach=r"""
**Four sweeps.** Go through a line and remember the last object: after a guard, the following empty cells are seen; a wall ends this. Doing this from left, right, top and bottom covers all views, and no cell is visited more than four times.

* Time: **O(m · n)** — four passes.
* Space: **O(m · n)** — the grid.
""",
            code=r"""
class CountUnguarded {
public:
    int countUnguarded(int m, int n, const std::vector<std::vector<int>>& guards,
                       const std::vector<std::vector<int>>& walls) {
        std::vector<std::vector<int>> grid(m, std::vector<int>(n));  // 0 free, 1 seen, 2 guard, 3 wall
        for (const std::vector<int>& g : guards) grid[g[0]][g[1]] = 2;
        for (const std::vector<int>& w : walls) grid[w[0]][w[1]] = 3;
        for (int r = 0; r < m; ++r) {
            sweep(grid, r, 0, 0, 1);
            sweep(grid, r, n - 1, 0, -1);
        }
        for (int c = 0; c < n; ++c) {
            sweep(grid, 0, c, 1, 0);
            sweep(grid, m - 1, c, -1, 0);
        }
        int free = 0;
        for (const std::vector<int>& row : grid)
            for (int x : row)
                if (x == 0) ++free;
        return free;
    }

private:
    void sweep(std::vector<std::vector<int>>& grid, int r, int c, int dr, int dc) {
        bool seen = false;
        for (; r >= 0 && c >= 0 && r < std::ssize(grid) && c < std::ssize(grid[0]); r += dr, c += dc) {
            if (grid[r][c] >= 2) seen = grid[r][c] == 2;
            else if (seen) grid[r][c] = 1;
        }
    }
};
""",
            trace=r"""
function run(m, n, G, W) {
  const g = [...Array(m)].map(() => new Array(n).fill('')); G.forEach(([r, c]) => (g[r][c] = 'G')); W.forEach(([r, c]) => (g[r][c] = '■')); const S = {}; const V = () => A.grid('grid (G guard, ■ wall)', g, { hl: S }); A.step('Sweep over the grid in four directions.', V()); const sw = (r, c, x, y) => { let s = false; for (; r >= 0 && c >= 0 && r < m && c < n; r += x, c += y) { if (g[r][c]) s = g[r][c] === 'G'; else if (s) S[`${r},${c}`] = 'bad'; } }; for (const [t, x, y] of [['left to right', 0, 1], ['right to left', 0, -1], ['top to bottom', 1, 0], ['bottom to top', -1, 0]]) { if (y) for (let r = 0; r < m; r++) sw(r, y > 0 ? 0 : n - 1, x, y); else for (let c = 0; c < n; c++) sw(x > 0 ? 0 : m - 1, c, x, y); A.step(`Sweep from ${t}: ${Object.keys(S).length} cells are seen so far.`, V()); } let f = 0; g.forEach((r, i) => r.forEach((x, j) => { if (!x && !S[`${i},${j}`]) { S[`${i},${j}`] = 'ok'; f++; } })); A.step(`${f} empty cells are not seen.`, V(), A.text('Result', f, 'ok'));
}
A.scenario('Three guards', '4 × 6', () => run(4, 6, [[0, 0], [1, 1], [2, 3]], [[0, 1], [2, 2], [1, 4]]));
A.scenario('Guard behind walls', '3 × 3', () => run(3, 3, [[1, 1]], [[0, 1], [1, 0], [2, 1], [1, 2]]));
""",
        ),
    ],
)
