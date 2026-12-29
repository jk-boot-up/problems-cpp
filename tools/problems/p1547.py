"""1547. Minimum Cost to Cut a Stick"""

PROBLEM = dict(
    num=1547,
    slug='minimum-cost-to-cut-a-stick',
    title='Minimum Cost to Cut a Stick',
    diff='Hard',
    topic='Multidimensional DP',
    spec=r"""
A stick of length `n` must be cut at all positions in `cuts`, in any order. A cut costs the current length of the piece. Return the lowest total cost.

**Example**
```
n = 7, cuts = [1,3,4,5]   → 16
n = 9, cuts = [5,6,1,4,2] → 22
```

**Constraints**
* `1 <= cuts.length <= 100`
""",
    test=r"""
static MinCostToCutStick solution;

TEST(examples) {
    expectEqual(16, solution.minCost(7, {1, 3, 4, 5}));
    expectEqual(22, solution.minCost(9, {5, 6, 1, 4, 2}));
    expectEqual(2, solution.minCost(2, {1}));
}
""",
    versions=[
        dict(
            name='Try every order',
            idea='Make each cut first and solve both pieces recursively.',
            approach=r"""
**Plain recursion.** The same pieces occur in many orders. Storing their results leads to the interval DP.

* Time: **O(3^c)** — `c` cuts; the number of calls triples with each additional cut.
* Space: **O(c)** — recursion depth.
""",
            code=r"""
class MinCostToCutStick {
public:
    int minCost(int n, const std::vector<int>& cuts) { return cut(0, n, cuts); }

private:
    int cut(int from, int to, const std::vector<int>& cuts) {
        int best = INT_MAX;
        for (int c : cuts)
            if (from < c && c < to) best = std::min(best, cut(from, c, cuts) + cut(c, to, cuts));
        return best == INT_MAX ? 0 : best + to - from;
    }
};
""",
            tc='exp',
            sc='n',
            trace=r"""
function run(n, c) {
  let k = 0; const p = [0, ...c.slice().sort((a, b) => a - b), n]; A.step('Try each cut as the first one.', A.arr('position', p)); const f = (a, b) => { const x = c.filter(y => y > a && y < b); if (!x.length) return 0; let m = Infinity, q; for (const y of x) { const v = f(a, y) + f(y, b); if (v < m) { m = v; q = y; } } k++; A.step(`Piece ${a} to ${b}: the best first cut is ${q}, cost ${m + b - a}.`, A.arr('position', p, { range: [p.indexOf(a), p.indexOf(b)], hl: { [p.indexOf(q)]: 'ok' } }), A.vars({ 'solved pieces': k })); return m + b - a; }; const r = f(0, n); A.step(`Lowest cost: ${r}.`, A.text('Result', r, 'ok'));
}
A.scenario('Three cuts', 'n = 10', () => run(10, [8, 2, 3]));
""",
        ),
        dict(
            name='DP over pieces between cuts',
            idea='Choose the first cut of each piece; it costs the length of the piece and leaves two independent ones.',
            approach=r"""
**Interval DP.** Sort the cuts and add the ends 0 and `n`. `cost[i][j]` is the cost to make all cuts strictly between the borders `i` and `j`: the length plus the minimum over the first cut `k` of `cost[i][k] + cost[k][j]`. Compute short intervals first.

* Time: **O(c³)** — `c` cuts: all intervals with all first cuts.
* Space: **O(c²)** — the table.
""",
            code=r"""
class MinCostToCutStick {
public:
    int minCost(int n, const std::vector<int>& cuts) {
        std::vector<int> at = cuts;
        at.push_back(0);
        at.push_back(n);
        std::sort(at.begin(), at.end());
        int m = std::ssize(at);
        std::vector<std::vector<int>> cost(m, std::vector<int>(m));
        for (int width = 2; width < m; ++width) {
            for (int i = 0; i + width < m; ++i) {
                int j = i + width;
                cost[i][j] = INT_MAX;
                for (int k = i + 1; k < j; ++k) {
                    cost[i][j] = std::min(cost[i][j], cost[i][k] + cost[k][j] + at[j] - at[i]);
                }
            }
        }
        return cost[0][m - 1];
    }
};
""",
            trace=r"""
function run(n, c) {
  const p = [0, ...c.slice().sort((a, b) => a - b), n], m = p.length, C = p.map(() => p.map(() => '')); for (let i = 0; i + 1 < m; i++) C[i][i + 1] = 0; A.step('Sorted cuts with both ends. A piece without cuts costs 0.', A.arr('position', p), A.grid('cost from border i to j', C)); for (let w = 2; w < m; w++) for (let i = 0; i + w < m; i++) { const j = i + w; let b = Infinity, q = 0; for (let k = i + 1; k < j; k++) if (C[i][k] + C[k][j] < b) { b = C[i][k] + C[k][j]; q = k; } C[i][j] = b + p[j] - p[i]; A.step(`Piece ${p[i]} to ${p[j]}: length ${p[j] - p[i]}, best first cut at ${p[q]}: ${p[j] - p[i]} + ${C[i][q]} + ${C[q][j]} = ${C[i][j]}.`, A.arr('position', p, { range: [i, j], hl: { [q]: 'ok' } }), A.grid('cost from border i to j', C, { hl: { [`${i},${j}`]: 'ok', [`${i},${q}`]: 'alt', [`${q},${j}`]: 'alt' } })); } A.step(`Lowest cost: ${C[0][m - 1]}.`, A.text('Result', C[0][m - 1], 'ok'));
}
A.scenario('Four cuts', 'n = 7', () => run(7, [1, 3, 4, 5]));
A.scenario('Three cuts', 'n = 10', () => run(10, [8, 2, 3]));
""",
        ),
    ],
)
