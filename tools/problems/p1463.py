"""1463. Cherry Pickup II"""

PROBLEM = dict(
    num=1463,
    slug='cherry-pickup-ii',
    title='Cherry Pickup II',
    diff='Hard',
    topic='Multidimensional DP',
    spec=r"""
Two robots start in the upper left and upper right corner and go down one row per step, each to one of the three cells below. Each cell is collected once, also if both stand on it. Return the largest number of cherries.

**Example**
```
[[3,1,1],[2,5,1],[1,5,5],[2,1,1]] → 24
```

**Constraints**
* up to `70 × 70` cells with up to `100` cherries
""",
    test=r"""
static CherryPickupTwo solution;

TEST(examples) {
    expectEqual(24, solution.cherryPickup({{3, 1, 1}, {2, 5, 1}, {1, 5, 5}, {2, 1, 1}}));
    expectEqual(28, solution.cherryPickup({{1, 0, 0, 0, 0, 0, 1},
                                           {2, 0, 0, 0, 0, 3, 0},
                                           {2, 0, 9, 0, 0, 0, 0},
                                           {0, 3, 0, 5, 4, 0, 0},
                                           {1, 0, 2, 3, 0, 0, 6}}));
    expectEqual(2, solution.cherryPickup({{1, 1}, {0, 0}}));
}
""",
    versions=[
        dict(
            name='Recursion with memory',
            idea='Ask how much can still be collected from here down.',
            approach=r"""
**Top down.** The state is row and both columns; its result is stored at the first computation. Only reachable states are visited, but all rows stay in memory.

* Time: **O(rows · cols²)** — each state once with nine moves.
* Space: **O(rows · cols²)** — the memory.
""",
            code=r"""
class CherryPickupTwo {
    std::vector<std::vector<int>> grid;
    std::vector<std::vector<std::vector<std::optional<int>>>> memo;

public:
    int cherryPickup(const std::vector<std::vector<int>>& grid) {
        this->grid = grid;
        int n = std::ssize(grid[0]);
        memo = std::vector<std::vector<std::vector<std::optional<int>>>>(
            grid.size(), std::vector<std::vector<std::optional<int>>>(n, std::vector<std::optional<int>>(n)));
        return collect(0, 0, n - 1);
    }

private:
    int collect(int r, int a, int b) {
        if (r == std::ssize(grid)) return 0;
        int n = std::ssize(grid[0]);
        if (a < 0 || b < 0 || a == n || b == n) return -1;  // outside: worse than any valid way
        if (memo[r][a][b].has_value()) return *memo[r][a][b];
        int below = 0;
        for (int p = a - 1; p <= a + 1; ++p)
            for (int q = b - 1; q <= b + 1; ++q) below = std::max(below, collect(r + 1, p, q));
        return *(memo[r][a][b] = below + grid[r][a] + (a == b ? 0 : grid[r][b]));
    }
};
""",
            tc='n3',
            sc='n3',
            trace=r"""
function run(G) {
  const n = G[0].length, M = {}; let c = 0; A.step('What can be collected from the start on?', A.grid('cherries', G, { hl: { '0,0': 'ok', [`0,${n - 1}`]: 'alt' } })); const f = (r, a, b) => { if (r === G.length) return 0; if (a < 0 || b < 0 || a >= n || b >= n) return -1; const k = `${r}: ${a}, ${b}`; if (k in M) { c++; return M[k]; } let m = 0; for (let p = a - 1; p <= a + 1; p++) for (let q = b - 1; q <= b + 1; q++) m = Math.max(m, f(r + 1, p, q)); M[k] = m + G[r][a] + (a === b ? 0 : G[r][b]); if (r < G.length - 1) A.step(`Row ${r}, columns ${a} and ${b}: ${G[r][a] + (a === b ? 0 : G[r][b])} here and ${m} below.`, A.grid('cherries', G, { hl: { [`${r},${a}`]: 'ok', [`${r},${b}`]: a === b ? 'ok' : 'alt' } }), A.vars({ 'stored states': Object.keys(M).length, 'found in memory': c })); return M[k]; }; const r = f(0, 0, n - 1); A.step(`${r} cherries.`, A.text('Result', r, 'ok'));
}
A.scenario('Four rows', '4 × 3', () => run([[3, 1, 1], [2, 5, 1], [1, 5, 5], [2, 1, 1]]));
""",
        ),
        dict(
            name='Row by row for both robots',
            idea='Both robots are always in the same row, so the state is just their two columns.',
            approach=r"""
**Move together.** `best[a][b]` is the largest number of cherries if the robots are in the columns `a` and `b` of the current row. It comes from the nine combinations of columns in the row above. If `a == b`, the cell counts once. Two tables are enough. The robots never need to cross, so only `a <= b` is computed.

* Time: **O(rows · cols²)** — nine predecessors per state.
* Space: **O(cols²)** — two tables.
""",
            code=r"""
class CherryPickupTwo {
public:
    int cherryPickup(const std::vector<std::vector<int>>& grid) {
        int n = std::ssize(grid[0]);
        std::vector<std::vector<int>> best(n, std::vector<int>(n, -1));
        best[0][n - 1] = grid[0][0] + grid[0][n - 1];
        for (int r = 1; r < std::ssize(grid); ++r) {
            std::vector<std::vector<int>> next(n, std::vector<int>(n));
            for (int a = 0; a < n; ++a) {
                for (int b = 0; b < n; ++b) {
                    next[a][b] = -1;
                    if (a > b) continue;
                    for (int p = std::max(0, a - 1); p <= std::min(n - 1, a + 1); ++p)
                        for (int q = std::max(0, b - 1); q <= std::min(n - 1, b + 1); ++q)
                            next[a][b] = std::max(next[a][b], best[p][q]);
                    if (next[a][b] >= 0) next[a][b] += a == b ? grid[r][a] : grid[r][a] + grid[r][b];
                }
            }
            best = std::move(next);
        }
        int max = 0;
        for (const std::vector<int>& row : best)
            for (int x : row) max = std::max(max, x);
        return max;
    }
};
""",
            trace=r"""
function run(G) {
  const n = G[0].length; let B = [...Array(n)].map(() => new Array(n).fill(-1)); B[0][n - 1] = G[0][0] + G[0][n - 1]; const P = [], S = b => b.map(r => r.map(x => (x < 0 ? '' : x))); A.step('Both robots start in the first row.', A.grid('cherries', G, { hl: { '0,0': 'ok', [`0,${n - 1}`]: 'alt' } }), A.grid('best by both columns', S(B))); for (let r = 1; r < G.length; r++) { const N = B.map(q => q.map(() => -1)), W = N.map(q => q.slice()); for (let a = 0; a < n; a++) for (let b = a; b < n; b++) { for (let p = Math.max(0, a - 1); p <= Math.min(n - 1, a + 1); p++) for (let q = Math.max(0, b - 1); q <= Math.min(n - 1, b + 1); q++) if (B[p][q] > N[a][b]) { N[a][b] = B[p][q]; W[a][b] = [p, q]; } if (N[a][b] >= 0) N[a][b] += a === b ? G[r][a] : G[r][a] + G[r][b]; } P.push(W); B = N; const h = {}; const m = Math.max(...B.flat()); B.forEach((q, i) => q.forEach((x, j) => { if (x === m) h[`${i},${j}`] = 'ok'; })); A.step(`Row ${r}: at most ${m} so far.`, A.grid('cherries', G, { hl: Object.fromEntries(G[r].map((_, c) => [`${r},${c}`, 'cur'])) }), A.grid('best by both columns', S(B), { hl: h })); } const m = Math.max(...B.flat()); let a = B.findIndex(q => q.includes(m)), b = B[a].indexOf(m); const h = {}; for (let r = G.length - 1; r >= 0; r--) { h[`${r},${a}`] = 'ok'; h[`${r},${b}`] = a === b ? 'cur' : 'alt'; if (r) [a, b] = P[r - 1][a][b]; } A.step('The ways of both robots.', A.grid('cherries', G, { hl: h })); A.step(`${m} cherries.`, A.text('Result', m, 'ok'));
}
A.scenario('Four rows', '4 × 3', () => run([[3, 1, 1], [2, 5, 1], [1, 5, 5], [2, 1, 1]]));
A.scenario('Wider field', '4 × 5', () => run([[1, 0, 0, 0, 2], [0, 7, 0, 1, 0], [3, 0, 4, 9, 0], [0, 2, 8, 0, 5]]));
""",
        ),
    ],
)
