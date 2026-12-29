"""741. Cherry Pickup"""

PROBLEM = dict(
    num=741,
    slug='cherry-pickup',
    title='Cherry Pickup',
    diff='Hard',
    topic='Multidimensional DP',
    spec=r"""
An `n x n` grid holds `1` (cherry), `0` (empty) or `-1` (thorn). Walk from the top-left to the bottom-right moving right or down, then back moving left or up,
picking up cherries (each only once) and avoiding thorns. Return the most cherries, or `0` if there is no way through.

**Example**
```
[[0,1,-1],[1,0,-1],[1,1,1]]  → 5
[[1,1,-1],[1,-1,1],[-1,1,1]] → 0
```

**Constraints**
* `1 <= n <= 50`, both corners are free of thorns
""",
    test=r"""
static CherryPickup solution;

TEST(examples) {
    expectEqual(5, solution.cherryPickup({{0, 1, -1}, {1, 0, -1}, {1, 1, 1}}));
    expectEqual(0, solution.cherryPickup({{1, 1, -1}, {1, -1, 1}, {-1, 1, 1}}));
    expectEqual(1, solution.cherryPickup({{1}}));
    expectEqual(15, solution.cherryPickup({{1, 1, 1, 1, 0, 0, 0},
                                           {0, 0, 0, 1, 0, 0, 0},
                                           {0, 0, 0, 1, 0, 0, 1},
                                           {1, 0, 0, 1, 0, 0, 0},
                                           {0, 0, 0, 1, 0, 0, 0},
                                           {0, 0, 0, 1, 0, 0, 0},
                                           {0, 0, 0, 1, 1, 1, 1}}));
}
""",
    versions=[
        dict(
            name='Memoized recursion over both walkers',
            idea='Recurse on (r1, c1, r2) with a cache; the fourth coordinate follows from the step count.',
            approach=r"""
**Top-down.** `best(r1, c1, r2)` is the most cherries both walkers can still collect; `c2 = r1 + c1 - r2`. Try all four combinations of moves and cache the result.
Same number of states as the table, but all of them stay in memory.

* Time: **O(n³)** — states, four moves each.
* Space: **O(n³)** — the cache.
""",
            code=r"""
class CherryPickup {
    std::vector<std::vector<int>> grid;
    std::vector<std::vector<std::vector<std::optional<int>>>> memo;

public:
    int cherryPickup(const std::vector<std::vector<int>>& grid) {
        int n = std::ssize(grid);
        this->grid = grid;
        memo = std::vector<std::vector<std::vector<std::optional<int>>>>(
            n, std::vector<std::vector<std::optional<int>>>(n, std::vector<std::optional<int>>(n)));
        return std::max(0, best(0, 0, 0));
    }

private:
    int best(int r1, int c1, int r2) {
        int n = std::ssize(grid), c2 = r1 + c1 - r2;
        if (r1 == n || c1 == n || r2 == n || c2 == n || grid[r1][c1] < 0 || grid[r2][c2] < 0) return -1'000'000;
        if (r1 == n - 1 && c1 == n - 1) return grid[r1][c1];
        if (memo[r1][c1][r2].has_value()) return *memo[r1][c1][r2];
        int next = std::max(std::max(best(r1 + 1, c1, r2 + 1), best(r1, c1 + 1, r2)),
                            std::max(best(r1 + 1, c1, r2), best(r1, c1 + 1, r2 + 1)));
        return *(memo[r1][c1][r2] = next + grid[r1][c1] + (r1 == r2 ? 0 : grid[r2][c2]));
    }
};
""",
            tc='exp',
            sc='exp',
            trace=r"""
function run(g) {
  const n = g.length, memo = new Map(); let hits = 0; A.step('best(r1, c1, r2) asks how much two walkers can still collect.', A.grid('grid', g));
  const f = (a, b, c) => { const d = a + b - c; if (a === n || b === n || c === n || d === n || g[a][b] < 0 || g[c][d] < 0) return -99; if (a === n - 1 && b === n - 1) return g[a][b]; const k = `${a},${b},${c}`; if (memo.has(k)) { hits++; return memo.get(k); } const v = Math.max(f(a + 1, b, c + 1), f(a, b + 1, c), f(a + 1, b, c), f(a, b + 1, c + 1)) + g[a][b] + (a === c ? 0 : g[c][d]); memo.set(k, v); A.step(`Walkers at (${a},${b}) and (${c},${d}): ${v < -50 ? 'no way through' : `${v} still to collect`}. Remember it.`, A.grid('grid', g, { hl: { [`${a},${b}`]: 'cur', [`${c},${d}`]: a === c ? 'cur' : 'alt' } }), A.vars({ states: memo.size, 'cache hits': hits })); return v; };
  const r = Math.max(0, f(0, 0, 0)); A.step(`Result: ${r} cherries.`, A.text('Result', r, r ? 'ok' : 'bad'));
}
A.scenario('LeetCode example', '3 × 3', () => run([[0, 1, -1], [1, 0, -1], [1, 1, 1]]));
""",
        ),
        dict(
            name='Two walkers at once',
            idea='Going there and back equals two walkers going there together; track both by diagonal.',
            approach=r"""
**Two walkers.** The way back, reversed, is another way there. So send two walkers from the start at the same time. After `t` steps they stand on the same
diagonal, so rows `r1` and `r2` describe the state (`c = t - r`). They share a cell only if `r1 == r2`; then count its cherry once. Each state comes from four
earlier ones: each walker came from above or from the left.

* Time: **O(n³)** — 2n diagonals times n² pairs of rows.
* Space: **O(n²)** — one table per diagonal.
""",
            code=r"""
class CherryPickup {
public:
    int cherryPickup(const std::vector<std::vector<int>>& grid) {
        int n = std::ssize(grid), none = -1'000'000;
        std::vector<std::vector<int>> dp(n, std::vector<int>(n, none));
        dp[0][0] = grid[0][0];
        for (int t = 1; t <= 2 * n - 2; ++t) {
            std::vector<std::vector<int>> next(n, std::vector<int>(n, none));
            for (int a = std::max(0, t - n + 1); a <= std::min(n - 1, t); ++a) {
                for (int b = a; b <= std::min(n - 1, t); ++b) {
                    int ga = grid[a][t - a], gb = grid[b][t - b];
                    if (ga < 0 || gb < 0) continue;
                    int best = dp[a][b];
                    if (a > 0) best = std::max(best, dp[a - 1][b]);
                    if (b > a) best = std::max(best, dp[a][b - 1]);
                    if (a > 0) best = std::max(best, dp[a - 1][b - 1]);
                    next[a][b] = best + (a == b ? ga : ga + gb);
                }
            }
            dp = std::move(next);
        }
        return std::max(0, dp[n - 1][n - 1]);
    }
};
""",
            trace=r"""
function run(g) {
  const n = g.length, N = -99; let dp = [[...Array(n)].map((_, i) => i ? N : g[0][0]), ...Array.from({ length: n - 1 }, () => new Array(n).fill(N))]; const s = m => m.map(r => r.map(v => v < -50 ? '✗' : v));
  A.step('Send two walkers from the start together. Both only move right or down.', A.grid('grid', g, { hl: { '0,0': 'cur' } }), A.grid('dp[row 1][row 2]', s(dp)));
  for (let t = 1; t <= 2 * n - 2; t++) { const nx = Array.from({ length: n }, () => new Array(n).fill(N)), hl = {}; for (let a = Math.max(0, t - n + 1); a <= Math.min(n - 1, t); a++) { hl[`${a},${t - a}`] = g[a][t - a] < 0 ? 'bad' : 'cur'; for (let b = a; b <= Math.min(n - 1, t); b++) { const x = g[a][t - a], y = g[b][t - b]; if (x < 0 || y < 0) continue; nx[a][b] = Math.max(dp[a][b], a ? dp[a - 1][b] : N, b > a ? dp[a][b - 1] : N, a ? dp[a - 1][b - 1] : N) + (a === b ? x : x + y); } } dp = nx; A.step(`Step ${t}: both walkers are on this diagonal. Each pair of rows keeps its best haul.`, A.grid('grid', g, { hl }), A.grid('dp[row 1][row 2]', s(dp))); }
  const r = Math.max(0, dp[n - 1][n - 1]); A.step(r ? `Both arrive with ${r} cherries in total.` : 'Thorns block every way through.', A.text('Result', r, r ? 'ok' : 'bad'));
}
A.scenario('LeetCode example', '3 × 3', () => run([[0, 1, -1], [1, 0, -1], [1, 1, 1]]));
A.scenario('Blocked', '3 × 3', () => run([[1, 1, -1], [1, -1, 1], [-1, 1, 1]]));
""",
        ),
    ],
)
