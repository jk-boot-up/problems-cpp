"""1266. Minimum Time Visiting All Points"""

PROBLEM = dict(
    num=1266,
    slug='minimum-time-visiting-all-points',
    title='Minimum Time Visiting All Points',
    diff='Easy',
    topic='Math',
    spec=r"""
In one second you can move one unit horizontally, vertically or diagonally. Return the time to visit all points in the given order.

**Example**
```
[[1,1],[3,4],[-1,0]] → 7
[[3,2],[-2,2]]       → 5
```

**Constraints**
* `1 <= n <= 100`
""",
    test=r"""
static VisitAllPoints solution;

TEST(examples) {
    expectEqual(7, solution.minTimeToVisitAllPoints({{1, 1}, {3, 4}, {-1, 0}}));
    expectEqual(5, solution.minTimeToVisitAllPoints({{3, 2}, {-2, 2}}));
    expectEqual(0, solution.minTimeToVisitAllPoints({{4, 4}}));
}
""",
    versions=[
        dict(
            name='Walk step by step',
            idea='Move one unit in the right direction until the point is reached.',
            approach=r"""
**Simulation.** In each second, both coordinates move towards the target by the sign of their difference.

* Time: **O(n · d)** — `d` is the largest distance between two points.
* Space: **O(1)**
""",
            code=r"""
class VisitAllPoints {
public:
    int minTimeToVisitAllPoints(const std::vector<std::vector<int>>& points) {
        int x = points[0][0], y = points[0][1], time = 0;
        for (const std::vector<int>& p : points) {
            while (x != p[0] || y != p[1]) {
                x += (p[0] > x) - (p[0] < x);
                y += (p[1] > y) - (p[1] < y);
                ++time;
            }
        }
        return time;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(P) {
  let [x, y] = P[0], t = 0; const T = {}; const V = q => A.grid('map (origin at the bottom left)', [...Array(6)].map((_, r) => [...Array(6)].map((_, c) => { const k = P.findIndex(p => p[0] === c && p[1] === 5 - r); return k >= 0 ? 'ABCD'[k] : ''; })), { hl: { ...T, [`${5 - y},${x}`]: 'cur' } }); A.step('Start at A.', V()); P.slice(1).forEach((p, i) => { while (x !== p[0] || y !== p[1]) { T[`${5 - y},${x}`] = 'sel'; const a = Math.sign(p[0] - x), b = Math.sign(p[1] - y); x += a; y += b; t++; A.step(`Towards ${'ABCD'[i + 1]}: a ${a && b ? 'diagonal' : 'straight'} step.`, V(), A.vars({ time: t })); } }); A.step(`${t} seconds.`, A.text('Result', t, 'ok'));
}
A.scenario('Three points', 'A, B, C', () => run([[0, 0], [2, 5], [5, 4]]));
""",
        ),
        dict(
            name='Larger of the two distances',
            idea='Diagonal steps cover both directions at once, so only the larger difference counts.',
            approach=r"""
**Chebyshev distance.** Between two points, go diagonally until one coordinate fits, then straight. This takes `max(|dx|, |dy|)` seconds. Add this up for all neighbours in the list.

* Time: **O(n)** — one calculation per pair of neighbours.
* Space: **O(1)**
""",
            code=r"""
class VisitAllPoints {
public:
    int minTimeToVisitAllPoints(const std::vector<std::vector<int>>& points) {
        int time = 0;
        for (int i = 1; i < std::ssize(points); ++i) {
            int dx = std::abs(points[i][0] - points[i - 1][0]), dy = std::abs(points[i][1] - points[i - 1][1]);
            time += std::max(dx, dy);
        }
        return time;
    }
};
""",
            trace=r"""
function run(P) {
  let t = 0; const L = P.map(p => `(${p.join(', ')})`); A.step('Go from point to point.', A.arr('points', L, { noIdx: true })); for (let i = 1; i < P.length; i++) { const x = Math.abs(P[i][0] - P[i - 1][0]), y = Math.abs(P[i][1] - P[i - 1][1]); A.step(`From ${L[i - 1]} to ${L[i]}: ${x} horizontally, ${y} vertically.`, A.arr('points', L, { noIdx: true, hl: { [i - 1]: 'alt', [i]: 'cur' } }), A.vars({ time: t })); t += Math.max(x, y); A.step(`${Math.min(x, y)} diagonal and ${Math.abs(x - y)} straight steps: ${Math.max(x, y)} seconds.`, A.arr('points', L, { noIdx: true, hl: { [i]: 'ok' } }), A.vars({ time: t })); } A.step(`${t} seconds.`, A.text('Result', t, 'ok'));
}
A.scenario('Three points', '7 seconds', () => run([[1, 1], [3, 4], [-1, 0]]));
A.scenario('Four points', 'different directions', () => run([[0, 0], [2, 5], [6, 5], [3, 1]]));
""",
        ),
    ],
)
