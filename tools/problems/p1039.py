"""1039. Minimum Score Triangulation of Polygon"""

PROBLEM = dict(
    num=1039,
    slug='minimum-score-triangulation-of-polygon',
    title='Minimum Score Triangulation of Polygon',
    diff='Medium',
    topic='Multidimensional DP',
    spec=r"""
A convex polygon has a value at each corner. Divide it into triangles; each one costs the product of its three corner values. Return the lowest total cost.

**Example**
```
[1,2,3]       → 6
[3,7,4,5]     → 144
[1,3,1,4,1,5] → 13
```

**Constraints**
* `3 <= n <= 50`
""",
    test=r"""
static PolygonTriangulation solution;

TEST(examples) {
    expectEqual(6, solution.minScoreTriangulation({1, 2, 3}));
    expectEqual(144, solution.minScoreTriangulation({3, 7, 4, 5}));
    expectEqual(13, solution.minScoreTriangulation({1, 3, 1, 4, 1, 5}));
}
""",
    versions=[
        dict(
            name='Plain recursion',
            idea='Try each third corner and solve both remaining parts again and again.',
            approach=r"""
**The same recursion without a table.** Equal parts are solved many times; only good for understanding the idea.

* Time: **O(3^n)** — every part is recomputed for each surrounding part.
* Space: **O(n)** — recursion depth.
""",
            code=r"""
class PolygonTriangulation {
public:
    int minScoreTriangulation(const std::vector<int>& values) {
        return cost(values, 0, static_cast<int>(values.size()) - 1);
    }

private:
    int cost(const std::vector<int>& v, int i, int j) {
        if (j - i < 2) return 0;
        int best = INT_MAX;
        for (int k = i + 1; k < j; ++k) best = std::min(best, cost(v, i, k) + cost(v, k, j) + v[i] * v[k] * v[j]);
        return best;
    }
};
""",
            tc='exp',
            sc='n',
            trace=r"""
function run(v) {
  const n = v.length; let c = 0; A.step('Lowest cost for the whole polygon?', A.arr('values', v)); const f = (i, j, d) => { if (j - i < 2) return 0; c++; let b = Infinity, y; for (let k = i + 1; k < j; k++) { const x = f(i, k, d + 1) + f(k, j, d + 1) + v[i] * v[k] * v[j]; if (x < b) { b = x; y = k; } } A.step(`Corners ${i} to ${j}: best third corner ${y}, cost ${b}.`, A.arr('values', v, { range: [i, j], hl: { [i]: 'cur', [j]: 'cur', [y]: 'ok' } }), A.vars({ depth: d, 'computed parts': c })); return b; }; const r = f(0, n - 1, 0); A.step(`Lowest cost ${r}.`, A.text('Result', r, 'ok'));
}
A.scenario('Five corners', '[3,7,4,5,2]', () => run([3, 7, 4, 5, 2]));
""",
        ),
        dict(
            name='The triangle on each edge',
            idea='The edge from i to j belongs to exactly one triangle; choose its third corner.',
            approach=r"""
**Interval DP.** `cost[i][j]` is the lowest cost for the part of the polygon between the corners `i` and `j`. The triangle with the side `i–j` has a third corner `k` in between and leaves two smaller parts. Neighbouring corners cost nothing.

* Time: **O(n³)** — `n²` parts with up to `n` corners.
* Space: **O(n²)** — the table.
""",
            code=r"""
class PolygonTriangulation {
public:
    int minScoreTriangulation(const std::vector<int>& values) {
        int n = std::ssize(values);
        std::vector<std::vector<int>> cost(n, std::vector<int>(n));
        for (int i = n - 3; i >= 0; --i) {
            for (int j = i + 2; j < n; ++j) {
                cost[i][j] = INT_MAX;
                for (int k = i + 1; k < j; ++k)
                    cost[i][j] = std::min(cost[i][j], cost[i][k] + cost[k][j] + values[i] * values[k] * values[j]);
            }
        }
        return cost[0][n - 1];
    }
};
""",
            trace=r"""
function run(v) {
  const n = v.length, C = v.map(() => v.map(() => 0)), K = {}, P = v.map((x, i) => ({ id: i, label: x, x: Math.round(130 + 95 * Math.sin(2 * Math.PI * i / n)), y: Math.round(125 - 95 * Math.cos(2 * Math.PI * i / n)) })), R = v.map((_, i) => [i, (i + 1) % n]); const S = () => C.map((r, i) => r.map((x, j) => (j < i ? '' : x))); A.step('The corners of the polygon with their values.', A.graph('polygon', P, R)); for (let i = n - 3; i >= 0; i--) for (let j = i + 2; j < n; j++) { let b = Infinity, y; for (let k = i + 1; k < j; k++) { const c = C[i][k] + C[k][j] + v[i] * v[k] * v[j]; if (c < b) { b = c; y = k; } } C[i][j] = b; K[`${i},${j}`] = y; A.step(`Corners ${i} to ${j}: triangle with corner ${y}, ${v[i]} · ${v[y]} · ${v[j]} = ${v[i] * v[y] * v[j]}${b > v[i] * v[y] * v[j] ? `, with the rest ${b}` : ''}.`, A.graph('polygon', P, [...R, [i, j], [i, y], [y, j]].filter((e, q, a) => a.findIndex(f => f.slice().sort().join() === e.slice().sort().join()) === q), { hl: { [i]: 'cur', [j]: 'cur', [y]: 'ok' } }), A.grid('cost', S(), { hl: { [`${i},${j}`]: 'cur' } })); } const D = []; (function f(i, j) { if (j - i < 2) return; const k = K[`${i},${j}`]; if (j - i < n - 1) D.push([i, j]); f(i, k); f(k, j); })(0, n - 1); A.step('The best division.', A.graph('polygon', P, [...R, ...D])); A.step(`Lowest cost ${C[0][n - 1]}.`, A.text('Result', C[0][n - 1], 'ok'));
}
A.scenario('Four corners', '[3,7,4,5]', () => run([3, 7, 4, 5]));
A.scenario('Six corners', '[1,3,1,4,1,5]', () => run([1, 3, 1, 4, 1, 5]));
""",
        ),
    ],
)
