"""837. New 21 Game"""

PROBLEM = dict(
    num=837,
    slug='new-21-game',
    title='New 21 Game',
    diff='Medium',
    topic='Sliding Window',
    spec=r"""
Alice starts with 0 points and draws numbers from `1` to `maxPts`, all equally likely, while she has fewer than `k` points. Return the probability that she ends with at most `n` points.

**Example**
```
n = 10, k = 1, maxPts = 10  → 1.0
n = 6, k = 1, maxPts = 10   → 0.6
n = 21, k = 17, maxPts = 10 → 0.73278
```

**Constraints**
* `0 <= k <= n <= 10^4`, `1 <= maxPts <= 10^4`
""",
    test=r"""
static TwentyOneGame solution;

TEST(examples) {
    expectNear(1.0, solution.new21Game(10, 1, 10), 1e-5);
    expectNear(0.6, solution.new21Game(6, 1, 10), 1e-5);
    expectNear(0.73278, solution.new21Game(21, 17, 10), 1e-5);
    expectNear(1.0, solution.new21Game(0, 0, 1), 1e-5);
}
""",
    versions=[
        dict(
            name='Average over all draws',
            idea='Go backwards and try every possible next number.',
            approach=r"""
**Direct DP.** `win[p]` is the probability of a good end with `p` points. For `p >= k`, it is 1 or 0. For fewer points, it is the average of the next `maxPts` values.

* Time: **O(k · maxPts)** — all draws for each state.
* Space: **O(k + maxPts)** — all reachable numbers of points.
""",
            code=r"""
class TwentyOneGame {
public:
    double new21Game(int n, int k, int maxPts) {
        std::vector<double> win(k + maxPts);
        for (int p = k; p < std::ssize(win); ++p) win[p] = p <= n ? 1 : 0;
        for (int p = k - 1; p >= 0; --p) {
            for (int draw = 1; draw <= maxPts; ++draw) win[p] += win[p + draw];
            win[p] /= maxPts;
        }
        return win[0];
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(n, k, m) {
  const W = new Array(k + m).fill(0), f = x => +x.toFixed(3); for (let p = k; p < k + m; p++) W[p] = p <= n ? 1 : 0; const S = i => W.map((x, p) => (p < i ? '' : f(x))); A.step(`From ${k} points on, the game is over: good up to ${n}.`, A.arr('win', S(k), { hl: Object.fromEntries(W.flatMap((x, p) => (p < k ? [] : [[p, x ? 'ok' : 'bad']]))) })); for (let p = k - 1; p >= 0; p--) { for (let d = 1; d <= m; d++) W[p] += W[p + d]; const s = f(W[p]); W[p] /= m; A.step(`${p} points: ${s} / ${m} = ${f(W[p])}.`, A.arr('win', S(p), { range: [p + 1, p + m], hl: { [p]: 'cur' } })); } A.step(`Probability ${f(W[0])}.`, A.text('Result', f(W[0]), 'ok'));
}
A.scenario('Short game', 'n = 7, k = 5, maxPts = 4', () => run(7, 5, 4));
""",
        ),
        dict(
            name='Sum of the last probabilities',
            idea='The probability of reaching i points is the average of a window of earlier probabilities.',
            approach=r"""
**Forward DP with a window.** `reach[i]` is the probability of having exactly `i` points at some time. It is the sum of `reach[j]` for all `j < k` from which one draw leads to `i`, divided by `maxPts`. From `i` to `i + 1`, this window gains one value and loses one. The end states are `k … n`.

* Time: **O(n)** — constant work per number of points.
* Space: **O(n)** — the probabilities.
""",
            code=r"""
class TwentyOneGame {
public:
    double new21Game(int n, int k, int maxPts) {
        if (k == 0) return 1;
        std::vector<double> reach(n + 1);
        reach[0] = 1;
        double window = 1, result = 0;
        for (int i = 1; i <= n; ++i) {
            reach[i] = window / maxPts;
            if (i < k) window += reach[i];
            else result += reach[i];
            if (i >= maxPts && i - maxPts < k) window -= reach[i - maxPts];
        }
        return result;
    }
};
""",
            trace=r"""
function run(n, k, m) {
  const R = new Array(n + 1).fill(''), f = x => +x.toFixed(3); const Q = [1]; let w = 1, r = 0; R[0] = 1; A.step(`Alice draws while she has fewer than ${k} points. She starts with 0.`, A.arr('reach', R, { hl: { 0: 'ok' } }), A.vars({ window: 1 })); for (let i = 1; i <= n; i++) { const a = Math.max(0, i - m), b = Math.min(k, i) - 1; Q[i] = w / m; R[i] = f(Q[i]); if (i < k) w += Q[i]; else r += Q[i]; const W = f(Q.slice(a, b + 1).reduce((x, y) => x + y, 0)); A.step(`${i} points: from ${a === b ? a : `${a} to ${b}`}, ${W} / ${m} = ${R[i]}.${i >= k ? ' Alice stops here.' : ''}`, A.arr('reach', R, { range: [a, b], hl: { [i]: i < k ? 'cur' : 'ok' } }), A.vars({ result: f(r) })); if (i >= m && i - m < k) w -= Q[i - m]; } A.step(`Probability ${f(r)}.`, A.text('Result', f(r), 'ok'));
}
A.scenario('Short game', 'n = 7, k = 5, maxPts = 4', () => run(7, 5, 4));
A.scenario('One draw', 'n = 6, k = 1, maxPts = 10', () => run(6, 1, 10));
""",
        ),
    ],
)
