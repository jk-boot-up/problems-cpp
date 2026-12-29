"""1254. Number of Closed Islands"""

PROBLEM = dict(
    num=1254,
    slug='number-of-closed-islands',
    title='Number of Closed Islands',
    diff='Medium',
    topic='Graph DFS',
    spec=r"""
In this grid **`0` is land** and `1` is water. An island is a 4-connected group of `0`s; it is **closed** if it is completely surrounded
by water (it does not touch the grid border). Return the number of closed islands.

**Example**
```
1 1 1 1 1 1 1 0
1 0 0 0 0 1 1 0
1 0 1 0 1 1 1 0      → 2
1 0 0 0 0 1 0 1
1 1 1 1 1 1 1 0
```

**Constraints**
* `1 <= rows, cols <= 100`
""",
    test=r"""
static NumberOfClosedIslands solution;

TEST(examples) {
    expectEqual(2, solution.closedIsland({{1, 1, 1, 1, 1, 1, 1, 0},
                                          {1, 0, 0, 0, 0, 1, 1, 0},
                                          {1, 0, 1, 0, 1, 1, 1, 0},
                                          {1, 0, 0, 0, 0, 1, 0, 1},
                                          {1, 1, 1, 1, 1, 1, 1, 0}}));
    expectEqual(1, solution.closedIsland({{0, 0, 1, 0, 0}, {0, 1, 0, 1, 0}, {0, 1, 1, 1, 0}}));
    expectEqual(2, solution.closedIsland({{1, 1, 1, 1, 1, 1, 1},
                                          {1, 0, 0, 0, 0, 0, 1},
                                          {1, 0, 1, 1, 1, 0, 1},
                                          {1, 0, 1, 0, 1, 0, 1},
                                          {1, 0, 1, 1, 1, 0, 1},
                                          {1, 0, 0, 0, 0, 0, 1},
                                          {1, 1, 1, 1, 1, 1, 1}}));
}
""",
    versions=[
        dict(
            name='Sink border islands, then count',
            idea='Remove islands that touch the border, then count the islands that remain.',
            approach=r"""
**Two flood fills.** First sink (turn into water) every island reachable from a border land cell; those are not closed. Then every
remaining island is closed: count them, sinking each as it is found. Work on a copy so the input is untouched.

* Time: **O(mn)** — each cell is sunk at most once.
* Space: **O(mn)** — the copy and the fill stack.
""",
            code=r"""
class NumberOfClosedIslands {
public:
    int closedIsland(const std::vector<std::vector<int>>& grid) {
        int m = std::ssize(grid), n = std::ssize(grid[0]);
        std::vector<std::vector<int>> g(m);
        for (int r = 0; r < m; ++r) g[r] = grid[r];
        for (int r = 0; r < m; ++r)
            for (int c = 0; c < n; ++c)
                if ((r == 0 || c == 0 || r == m - 1 || c == n - 1) && g[r][c] == 0) sink(g, r, c);
        int count = 0;
        for (int r = 0; r < m; ++r)
            for (int c = 0; c < n; ++c)
                if (g[r][c] == 0) {
                    ++count;
                    sink(g, r, c);
                }
        return count;
    }

private:
    void sink(std::vector<std::vector<int>>& g, int r0, int c0) {
        std::stack<std::vector<int>> stack;
        g[r0][c0] = 1;
        stack.push({r0, c0});
        std::vector<std::vector<int>> dirs = {{1, 0}, {-1, 0}, {0, 1}, {0, -1}};
        while (!stack.empty()) {
            std::vector<int> p = std::move(stack.top());
            stack.pop();
            for (const std::vector<int>& d : dirs) {
                int r = p[0] + d[0], c = p[1] + d[1];
                if (r >= 0 && c >= 0 && r < std::ssize(g) && c < std::ssize(g[0]) && g[r][c] == 0) {
                    g[r][c] = 1;
                    stack.push({r, c});
                }
            }
        }
    }
};
""",
            trace=r"""
function run(grid) {
  const g = grid.map(r => r.slice()), m = g.length, n = g[0].length, hl = {};
  const fill = (r0, c0, cls) => { const st = [[r0, c0]], cells = []; g[r0][c0] = 1; while (st.length) { const [r, c] = st.pop(); cells.push([r, c]); hl[`${r},${c}`] = cls; [[1, 0], [-1, 0], [0, 1], [0, -1]].forEach(([dr, dc]) => { const a = r + dr, b = c + dc; if (a >= 0 && b >= 0 && a < m && b < n && g[a][b] === 0) { g[a][b] = 1; st.push([a, b]); } }); } return cells; };
  A.step('Here 0 is land. Islands touching the border are not closed, so remove them first.', A.grid('grid', grid));
  for (let r = 0; r < m; r++) for (let c = 0; c < n; c++) if ((r === 0 || c === 0 || r === m - 1 || c === n - 1) && g[r][c] === 0) { const cells = fill(r, c, 'bad'); A.step(`The island at (${r},${c}) touches the border (${cells.length} cell${cells.length === 1 ? '' : 's'}): not closed.`, A.grid('grid', grid, { hl })); }
  let count = 0;
  for (let r = 0; r < m; r++) for (let c = 0; c < n; c++) if (g[r][c] === 0) { count++; const cells = fill(r, c, 'ok'); A.step(`Island #${count} at (${r},${c}) is surrounded by water: closed (${cells.length} cell${cells.length === 1 ? '' : 's'}).`, A.grid('grid', grid, { hl })); }
  A.step(`Closed islands: ${count}.`, A.text('Result', count, 'ok'));
}
A.scenario('Example', '5 × 8', () => run([[1, 1, 1, 1, 1, 1, 1, 0], [1, 0, 0, 0, 0, 1, 1, 0], [1, 0, 1, 0, 1, 1, 1, 0], [1, 0, 0, 0, 0, 1, 0, 1], [1, 1, 1, 1, 1, 1, 1, 0]]));
""",
        ),
        dict(
            name='Ask each island once',
            idea='The search of an island also reports whether it reached the border.',
            approach=r"""
**One pass.** The search returns false if it leaves the grid. All four directions must be searched in any case, so that the whole island is marked; therefore, use `&` instead of `&&`.

* Time: **O(m · n)** — each cell is marked once.
* Space: **O(m · n)** — recursion depth in the worst case; the grid is used for the marks.
""",
            code=r"""
class NumberOfClosedIslands {
public:
    int closedIsland(std::vector<std::vector<int>> grid) {
        int closed = 0;
        for (int r = 0; r < std::ssize(grid); ++r)
            for (int c = 0; c < std::ssize(grid[0]); ++c)
                if (grid[r][c] == 0 && enclosed(grid, r, c)) ++closed;
        return closed;
    }

private:
    bool enclosed(std::vector<std::vector<int>>& grid, int r, int c) {
        if (r < 0 || c < 0 || r == std::ssize(grid) || c == std::ssize(grid[0])) return false;
        if (grid[r][c] != 0) return true;
        grid[r][c] = 2;
        bool below = enclosed(grid, r + 1, c), above = enclosed(grid, r - 1, c);
        bool right = enclosed(grid, r, c + 1), left = enclosed(grid, r, c - 1);
        return below && above && right && left;
    }
};
""",
            tc='n2',
            sc='n2',
            trace=r"""
function run(G) {
  G = G.map(r => r.slice()); const D = {}; let k = 0; const f = (r, c, L) => { if (G[r]?.[c] === undefined) return false; if (G[r][c]) return true; G[r][c] = 2; L.push(`${r},${c}`); let o = true; for (const [x, y] of [[r + 1, c], [r - 1, c], [r, c + 1], [r, c - 1]]) o = f(x, y, L) && o; return o; }; A.step('0 is land, 1 is water.', A.grid('grid', G)); for (let r = 0; r < G.length; r++) for (let c = 0; c < G[0].length; c++) if (!G[r][c]) { A.step(`Island found at (${r}, ${c}).`, A.grid('grid', G, { hl: { ...D, [`${r},${c}`]: 'cur' } }), A.vars({ closed: k })); const L = [], o = f(r, c, L); if (o) k++; L.forEach(p => (D[p] = o ? 'ok' : 'bad')); A.step(`${L.length} cell${L.length > 1 ? 's' : ''}: ${o ? 'closed' : 'the search left the grid, not closed'}.`, A.grid('grid', G, { hl: { ...D } }), A.vars({ closed: k })); } A.step(`${k}.`, A.text('Result', k, 'ok'));
}
A.scenario('Two closed islands', '5 × 8 grid', () => run([[1, 1, 1, 1, 1, 1, 1, 0], [1, 0, 0, 0, 0, 1, 1, 0], [1, 0, 1, 0, 1, 1, 1, 0], [1, 0, 0, 0, 0, 1, 0, 1], [1, 1, 1, 1, 1, 1, 1, 0]]));
""",
        ),
    ],
)
