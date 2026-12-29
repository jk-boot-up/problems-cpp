"""63. Unique Paths II"""

PROBLEM = dict(
    num=63,
    slug='unique-paths-ii',
    title='Unique Paths II',
    diff='Medium',
    topic='Multidimensional DP',
    spec=r"""
A robot starts at the top-left of an `m × n` grid and moves only **right** or **down** to the bottom-right. Cells with `1` are
obstacles. Return the number of unique paths (it fits in 32 bits).

**Example**
```
[[0,0,0],
 [0,1,0],
 [0,0,0]] → 2
```

**Constraints**
* `1 <= m, n <= 100`
""",
    test=r"""
static UniquePathsII solution;

TEST(centreObstacle) { expectEqual(2, solution.uniquePathsWithObstacles({{0, 0, 0}, {0, 1, 0}, {0, 0, 0}})); }

TEST(blockedStart) { expectEqual(0, solution.uniquePathsWithObstacles({{1}})); }

TEST(column) { expectEqual(1, solution.uniquePathsWithObstacles({{0, 1}, {0, 0}})); }
""",
    versions=[
        dict(
            name='Recursion',
            idea='Add the ways from the cell above and from the cell on the left.',
            approach=r"""
**Direct translation.** An obstacle or a cell outside of the grid has no way. The start has exactly one. The same cells are computed for every way that leads through them.

* Time: **O(2^(m+n))** — two calls per cell.
* Space: **O(m + n)** — recursion depth.
""",
            code=r"""
class UniquePathsII {
public:
    int uniquePathsWithObstacles(const std::vector<std::vector<int>>& obstacleGrid) {
        return ways(obstacleGrid, static_cast<int>(obstacleGrid.size()) - 1,
                    static_cast<int>(obstacleGrid[0].size()) - 1);
    }

private:
    int ways(const std::vector<std::vector<int>>& grid, int r, int c) {
        if (r < 0 || c < 0 || grid[r][c] == 1) return 0;
        if (r == 0 && c == 0) return 1;
        return ways(grid, r - 1, c) + ways(grid, r, c - 1);
    }
};
""",
            tc='exp',
            sc='n',
            trace=r"""
function run(G) {
  const m = G.length, n = G[0].length, P = {}; let w = 0; A.step('Go back from the goal to the start.', A.grid('grid', G)); const V = (h) => [A.grid('grid', G, { hl: { ...P, ...h } }), A.vars({ ways: w })]; const f = (r, c) => { if (r < 0 || c < 0) return; const k = `${r},${c}`; if (G[r][c]) { A.step(`Obstacle at (${r}, ${c}).`, V({ [k]: 'bad' })); return; } P[k] = 'sel'; if (!r && !c) { w++; A.step(`The start is reached: way ${w}.`, V(Object.fromEntries(Object.keys(P).map(x => [x, 'ok'])))); } else { A.step(`At (${r}, ${c}): look up and left.`, V({ [k]: 'cur' })); f(r - 1, c); f(r, c - 1); } delete P[k]; }; f(m - 1, n - 1); A.step(`${w} way${w === 1 ? '' : 's'}.`, A.text('Result', w, w ? 'ok' : 'bad'));
}
A.scenario('Obstacle in the middle', '3 × 3', () => run([[0, 0, 0], [0, 1, 0], [0, 0, 0]]));
A.scenario('Wall with a gap', '3 × 3', () => run([[0, 0, 0], [1, 1, 0], [0, 0, 0]]));
""",
        ),
        dict(
            name='One rolling row',
            idea='Paths into a cell = paths from above + paths from the left, and an obstacle cell has zero paths.',
            approach=r"""
**Counting DP.** `dp[j]` is the number of ways into column `j` of the current row: `dp[j] = 0` on an obstacle, otherwise
`dp[j] += dp[j - 1]` (above is what is already in `dp[j]`, plus the left neighbour).

* Time: **O(m·n)** — each cell once.
* Space: **O(n)** — one row.
""",
            code=r"""
class UniquePathsII {
public:
    int uniquePathsWithObstacles(const std::vector<std::vector<int>>& obstacleGrid) {
        int n = std::ssize(obstacleGrid[0]);
        std::vector<int> dp(n);
        dp[0] = 1;
        for (const std::vector<int>& row : obstacleGrid) {
            for (int j = 0; j < n; ++j) {
                if (row[j] == 1) dp[j] = 0;
                else if (j > 0) dp[j] += dp[j - 1];
            }
        }
        return dp[n - 1];
    }
};
""",
            trace=r"""
function run(g) {
  const m = g.length, n = g[0].length, ways = g.map(r => r.map(() => '')), dp = new Array(n).fill(0); dp[0] = 1;
  const view = (msg, i, j) => A.step(msg, A.grid('paths into each cell', ways, { hl: g.flatMap((r, x) => r.map((v, y) => [`${x},${y}`, v ? 'bad' : x === i && y === j ? 'cur' : ways[x][y] !== '' ? 'ok' : ''])) }));
  view('Red cells are obstacles. Each free cell counts the paths from above plus the paths from the left.', -1, -1);
  for (let i = 0; i < m; i++) for (let j = 0; j < n; j++) {
    if (g[i][j]) { dp[j] = 0; ways[i][j] = '✕'; view(`(${i},${j}) is an obstacle: 0 paths.`, i, j); continue; }
    if (j) dp[j] += dp[j - 1];
    ways[i][j] = dp[j];
    view(`(${i},${j}): ${dp[j]} path${dp[j] === 1 ? '' : 's'}.`, i, j);
  }
  A.step(`${dp[n - 1]} unique path${dp[n - 1] === 1 ? '' : 's'}.`, A.text('Result', dp[n - 1], 'ok'));
}
A.scenario('Centre obstacle', '[[0,0,0],[0,1,0],[0,0,0]]', () => run([[0, 0, 0], [0, 1, 0], [0, 0, 0]]));
A.scenario('Wall with a gap', '[[0,0,0,0],[1,1,0,1],[0,0,0,0]]', () => run([[0, 0, 0, 0], [1, 1, 0, 1], [0, 0, 0, 0]]));
""",
        ),
    ],
)
