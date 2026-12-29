"""2101. Detonate the Maximum Bombs"""

PROBLEM = dict(
    num=2101,
    slug='detonate-the-maximum-bombs',
    title='Detonate the Maximum Bombs',
    diff='Medium',
    topic='Graph DFS',
    spec=r"""
`bombs[i] = [x, y, r]`. A detonating bomb sets off every bomb whose centre is within its radius, and those go on in the same way. Return the most bombs that detonate if you start one.

**Example**
```
[[2,1,3],[6,1,4]]                            → 2
[[1,1,5],[10,10,5]]                          → 1
[[1,2,3],[2,3,1],[3,4,2],[4,5,3],[5,6,4]]    → 5
```

**Constraints**
* up to `100` bombs, values up to `10^5`
""",
    test=r"""
static DetonateBombs solution;

TEST(examples) {
    expectEqual(2, solution.maximumDetonation({{2, 1, 3}, {6, 1, 4}}));
    expectEqual(1, solution.maximumDetonation({{1, 1, 5}, {10, 10, 5}}));
    expectEqual(5, solution.maximumDetonation({{1, 2, 3}, {2, 3, 1}, {3, 4, 2}, {4, 5, 3}, {5, 6, 4}}));
    expectEqual(1, solution.maximumDetonation({{1, 1, 100000}, {100000, 100000, 1}}));
}
""",
    versions=[
        dict(
            name='Transitive closure',
            idea='Compute for all pairs whether one bomb finally sets off the other.',
            approach=r"""
**Warshall's algorithm.** Start with the direct edges. For every middle bomb `m`, a bomb that reaches `m` also reaches everything `m` reaches. At the end, count the entries in each row.

* Time: **O(n³)** — three nested loops.
* Space: **O(n²)** — the matrix.
""",
            code=r"""
class DetonateBombs {
public:
    int maximumDetonation(const std::vector<std::vector<int>>& bombs) {
        int n = std::ssize(bombs), best = 0;
        std::vector<std::vector<bool>> reach(n, std::vector<bool>(n));
        for (int i = 0; i < n; ++i) {
            for (int j = 0; j < n; ++j) {
                long long dx = bombs[i][0] - bombs[j][0], dy = bombs[i][1] - bombs[j][1], r = bombs[i][2];
                reach[i][j] = dx * dx + dy * dy <= r * r;
            }
        }
        for (int m = 0; m < n; ++m)
            for (int i = 0; i < n; ++i)
                for (int j = 0; j < n && reach[i][m]; ++j) reach[i][j] = reach[i][j] || reach[m][j];
        for (const std::vector<bool>& row : reach) {
            int count = 0;
            for (bool b : row)
                if (b) ++count;
            best = std::max(best, count);
        }
        return best;
    }
};
""",
            tc='n3',
            sc='n2',
            trace=r"""
function run(B) {
  const n = B.length, R = B.map(a => B.map(b => ((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2 <= a[2] ** 2 ? 1 : 0))); A.step('Row i, column j: does bomb i reach bomb j directly?', A.grid('reach', R)); for (let m = 0; m < n; m++) { const hl = {}; for (let i = 0; i < n; i++) if (R[i][m]) for (let j = 0; j < n; j++) if (R[m][j] && !R[i][j]) { R[i][j] = 1; hl[`${i},${j}`] = 'ok'; } A.step(`Through bomb ${m}: ${Object.keys(hl).length || 'no'} new connection${Object.keys(hl).length === 1 ? '' : 's'}.`, A.grid('reach', R, { hl })); } const c = R.map(r => r.reduce((a, b) => a + b)), b = Math.max(...c); A.step('Count the ones in each row.', A.grid('reach', R), A.arr('bombs per start', c, { hl: { [c.indexOf(b)]: 'ok' } })); A.step(`At most ${b} bombs.`, A.text('Result', b, 'ok'));
}
A.scenario('Chain of five', '5 bombs', () => run([[1, 2, 3], [2, 3, 1], [3, 4, 2], [4, 5, 3], [5, 6, 4]]));
""",
        ),
        dict(
            name='DFS from every bomb',
            idea='Draw an edge from a bomb to all bombs in its range and count how many can be reached.',
            approach=r"""
**Directed reachability.** Bomb `a` reaches `b` if `dx² + dy² <= r²` (as `long long`, without roots). This need not hold the other way round, so groups of a union find would be wrong. Run a search from each bomb and take the largest number of visited bombs.

* Time: **O(n³)** — `n` searches, each testing all pairs.
* Space: **O(n)** — visited marks and recursion.
""",
            code=r"""
class DetonateBombs {
public:
    int maximumDetonation(const std::vector<std::vector<int>>& bombs) {
        int best = 0;
        for (int i = 0; i < std::ssize(bombs); ++i) {
            std::vector<bool> gone(bombs.size());
            best = std::max(best, detonate(bombs, i, gone));
        }
        return best;
    }

private:
    int detonate(const std::vector<std::vector<int>>& bombs, int i, std::vector<bool>& gone) {
        gone[i] = true;
        int count = 1;
        for (int j = 0; j < std::ssize(bombs); ++j)
            if (!gone[j] && reaches(bombs[i], bombs[j])) count += detonate(bombs, j, gone);
        return count;
    }

    bool reaches(const std::vector<int>& a, const std::vector<int>& b) {
        long long dx = a[0] - b[0], dy = a[1] - b[1], r = a[2];
        return dx * dx + dy * dy <= r * r;
    }
};
""",
            trace=r"""
function run(B) {
  const n = B.length, X = B.map(b => b[0]), Y = B.map(b => b[1]), sc = (v, a, s) => { const l = Math.min(...a), h = Math.max(...a); return Math.round(50 + (h > l ? (v - l) / (h - l) : 0.5) * s); }; const N = B.map((b, i) => ({ id: i, label: `${i} r${b[2]}`, x: sc(b[0], X, 330), y: sc(b[1], Y, 200) })), E = []; B.forEach((a, i) => B.forEach((b, j) => { if (i !== j && (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2 <= a[2] ** 2) E.push([i, j]); })); let m = 0; A.step('An arrow leads to every bomb in range. r is the radius.', A.graph('bombs', N, E, { directed: true })); for (let i = 0; i < n; i++) { const s = new Set(), f = u => { s.add(u); E.forEach(([a, b]) => { if (a === u && !s.has(b)) f(b); }); }; f(i); const w = s.size > m; m = Math.max(m, s.size); A.step(`Start with bomb ${i}: ${s.size} detonate${s.size === 1 ? 's' : ''}${w ? ', the most so far' : ''}.`, A.graph('bombs', N, E, { directed: true, hl: { ...Object.fromEntries([...s].map(x => [x, 'ok'])), [i]: 'cur' } }), A.vars({ best: m })); } A.step(`At most ${m} bombs.`, A.text('Result', m, 'ok'));
}
A.scenario('Chain of five', '5 bombs', () => run([[1, 2, 3], [2, 3, 1], [3, 4, 2], [4, 5, 3], [5, 6, 4]]));
A.scenario('One direction only', '3 bombs', () => run([[2, 1, 3], [6, 1, 4], [12, 4, 2]]));
""",
        ),
    ],
)
