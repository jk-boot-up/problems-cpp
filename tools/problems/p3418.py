"""3418. Maximum Amount of Money Robot Can Earn"""

PROBLEM = dict(
    num=3418,
    slug='maximum-amount-of-money-robot-can-earn',
    title='Maximum Amount of Money Robot Can Earn',
    diff='Medium',
    topic='Multidimensional DP',
    spec=r"""
A robot goes from the upper left to the lower right cell, only right or down. It collects positive values and loses negative ones to robbers. It may neutralize the robbers in at most 2 cells, which then cost nothing. Return the largest profit (it can be negative).

**Example**
```
[[0,1,-1],[1,-2,3],[2,-3,4]] → 8
[[10,10,10],[10,10,10]]      → 40
```

**Constraints**
* up to `500 × 500` cells
""",
    test=r"""
static RobotMoney solution;

TEST(examples) {
    expectEqual(8, solution.maximumAmount({{0, 1, -1}, {1, -2, 3}, {2, -3, 4}}));
    expectEqual(40, solution.maximumAmount({{10, 10, 10}, {10, 10, 10}}));
    expectEqual(0, solution.maximumAmount({{-5}}));
    expectEqual(-3, solution.maximumAmount({{-5, -3, -4}}));
}
""",
    versions=[
        dict(
            name='Recursion with memory',
            idea='Ask for the best profit from a cell to the goal.',
            approach=r"""
**Top down.** The state is the cell and the number of neutralizations left. Each state is computed once and stored.

* Time: **O(m · n)** — three states per cell.
* Space: **O(m · n)** — memory and recursion depth `m + n`.
""",
            code=r"""
class RobotMoney {
    std::vector<std::vector<int>> coins;
    std::vector<std::vector<std::vector<std::optional<int>>>> memo;

public:
    int maximumAmount(const std::vector<std::vector<int>>& coins) {
        this->coins = coins;
        memo = std::vector<std::vector<std::vector<std::optional<int>>>>(
            coins.size(),
            std::vector<std::vector<std::optional<int>>>(coins[0].size(), std::vector<std::optional<int>>(3)));
        return profit(0, 0, 2);
    }

private:
    int profit(int r, int c, int left) {
        int m = std::ssize(coins), n = std::ssize(coins[0]);
        if (r == m || c == n) return INT_MIN / 2;
        if (memo[r][c][left].has_value()) return *memo[r][c][left];
        bool goal = r == m - 1 && c == n - 1;
        int best = coins[r][c] + (goal ? 0 : std::max(profit(r + 1, c, left), profit(r, c + 1, left)));
        if (coins[r][c] < 0 && left > 0)
            best = std::max(best, goal ? 0 : std::max(profit(r + 1, c, left - 1), profit(r, c + 1, left - 1)));
        memo[r][c][left] = best;
        return best;
    }
};
""",
            tc='n2',
            sc='n2',
            trace=r"""
function run(G) {
  const m = G.length, n = G[0].length, M = {}; let h = 0; A.step('Best profit from the start to the goal with two neutralizations?', A.grid('coins', G)); const f = (r, c, l) => { if (r === m || c === n) return -1e9; const k = [r, c, l].join(); if (k in M) { h++; return M[k]; } const g = r === m - 1 && c === n - 1, w = q => (g ? 0 : Math.max(f(r + 1, c, q), f(r, c + 1, q))); let b = G[r][c] + w(l); if (G[r][c] < 0 && l) b = Math.max(b, w(l - 1)); M[k] = b; A.step(`From cell ${r}, ${c} with ${l} left: ${b}.`, A.grid('coins', G, { hl: { [`${r},${c}`]: 'cur' } }), A.grid(`profit with ${l} left`, G.map((q, i) => q.map((_, j) => M[[i, j, l].join()] ?? '')), { hl: { [`${r},${c}`]: 'ok' } }), A.vars({ 'stored states': Object.keys(M).length, 'found in memory': h })); return b; }; const r = f(0, 0, 2); A.step(`Largest profit ${r}.`, A.text('Result', r, 'ok'));
}
A.scenario('Robbers on the way', '3 × 3', () => run([[0, 1, -1], [1, -2, 3], [2, -3, 4]]));
""",
        ),
        dict(
            name='Three values per cell',
            idea='Keep the best profit with zero, one or two robbers neutralized.',
            approach=r"""
**DP with a counter.** `best[c][k]` is the largest profit at column `c` of the current row with at most `k` neutralized cells. Come from above or from the left with the same `k` and take the value; if it is negative, coming with `k - 1` and taking nothing is another choice. One row is enough.

* Time: **O(m · n)** — three values per cell.
* Space: **O(n)** — one row.
""",
            code=r"""
class RobotMoney {
public:
    int maximumAmount(const std::vector<std::vector<int>>& coins) {
        int n = std::ssize(coins[0]);
        std::vector<std::vector<int>> best(n + 1, std::vector<int>(3, INT_MIN / 2));
        // best[0]: border on the left
        std::fill(best[1].begin(), best[1].end(), 0);  // so that the first cell has a predecessor
        for (const std::vector<int>& row : coins) {
            for (int c = 1; c <= n; ++c) {
                for (int k = 2; k >= 0; --k) {
                    int value = std::max(best[c][k], best[c - 1][k]) + row[c - 1];
                    if (k > 0) value = std::max(value, std::max(best[c][k - 1], best[c - 1][k - 1]));
                    best[c][k] = value;
                }
            }
        }
        return best[n][2];
    }
};
""",
            trace=r"""
function run(G) {
  const m = G.length, n = G[0].length, L = -1e9, T = [0, 1, 2].map(() => G.map(r => r.map(() => ''))), g = (k, r, c) => (r < 0 || c < 0 ? (r + c === -1 && (r === 0 || c === 0) ? 0 : L) : T[k][r][c]); A.step('Values of the cells; negative ones are robbers.', A.grid('coins', G)); for (let r = 0; r < m; r++) for (let c = 0; c < n; c++) { const F = r || c ? k => Math.max(r ? T[k][r - 1][c] : L, c ? T[k][r][c - 1] : L) : () => 0; for (let k = 0; k < 3; k++) T[k][r][c] = Math.max(F(k) + G[r][c], k ? F(k - 1) : L); A.step(`Value ${G[r][c]}: best profit ${T[0][r][c]} without help, ${T[1][r][c]} with one, ${T[2][r][c]} with two neutralized cells.`, A.grid('coins', G, { hl: { [`${r},${c}`]: G[r][c] < 0 ? 'bad' : 'cur' } }), T.map((t, k) => A.grid(`up to ${k} neutralized`, t, { hl: { [`${r},${c}`]: 'cur' } }))); } const x = T[2][m - 1][n - 1]; A.step(`Largest profit ${x}.`, A.text('Result', x, x < 0 ? 'bad' : 'ok'));
}
A.scenario('Robbers on the way', '3 × 3', () => run([[0, 1, -1], [1, -2, 3], [2, -3, 4]]));
A.scenario('Three robbers in a row', '1 × 4', () => run([[-5, -3, 2, -4]]));
""",
        ),
    ],
)
