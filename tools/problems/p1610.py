"""1610. Maximum Number of Visible Points"""

PROBLEM = dict(
    num=1610,
    slug='maximum-number-of-visible-points',
    title='Maximum Number of Visible Points',
    diff='Hard',
    topic='Sliding Window',
    spec=r"""
You stand at `location` and can turn freely. Your field of view covers `angle` degrees, borders included. Return the largest number of points visible at once. Points at your own location are always visible.

**Example**
```
points = [[2,1],[2,2],[3,3]], angle = 90, location = [1,1] → 3
points = [[1,0],[2,1]], angle = 13, location = [1,1]       → 1
```

**Constraints**
* up to `10^5` points, `0 <= angle < 360`
""",
    test=r"""
static MaxVisiblePoints solution;

TEST(examples) {
    expectEqual(3, solution.visiblePoints({{2, 1}, {2, 2}, {3, 3}}, 90, {1, 1}));
    expectEqual(4, solution.visiblePoints({{2, 1}, {2, 2}, {3, 4}, {1, 1}}, 90, {1, 1}));
    expectEqual(1, solution.visiblePoints({{1, 0}, {2, 1}}, 13, {1, 1}));
    expectEqual(2, solution.visiblePoints({{0, 1}, {0, 0}}, 60, {1, 1}));
}
""",
    versions=[
        dict(
            name='Start at every point',
            idea='The best view can be turned until its edge touches a point; test each of these views.',
            approach=r"""
**Brute force.** For each direction, count all points whose direction is at most `angle` further counterclockwise.

* Time: **O(n²)** — all pairs.
* Space: **O(n)** — the directions.
""",
            code=r"""
class MaxVisiblePoints {
public:
    int visiblePoints(const std::vector<std::vector<int>>& points, int angle, const std::vector<int>& location) {
        std::vector<double> directions;
        for (const std::vector<int>& p : points) {
            int dx = p[0] - location[0], dy = p[1] - location[1];
            if (dx != 0 || dy != 0) directions.push_back(std::atan2(dy, dx) * 180 / std::numbers::pi);
        }
        int best = 0;
        for (double from : directions) {
            int count = 0;
            for (double x : directions) {
                if (std::fmod(x - from + 360, 360) <= angle + 1e-9) ++count;
            }
            best = std::max(best, count);
        }
        return best + static_cast<int>(points.size() - directions.size());
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(P, ang, L) {
  let h = 0; const D = []; P.forEach(([x, y]) => (x === L[0] && y === L[1] ? h++ : D.push(Math.round(Math.atan2(y - L[1], x - L[0]) * 1800 / Math.PI) / 10))); A.step('Compute the direction of every point.', A.arr('degrees', D)); let b = 0; D.forEach((f, i) => { const o = D.map(x => (x - f + 360) % 360 <= ang + 1e-9), c = o.filter(Boolean).length; b = Math.max(b, c); A.step(`View starting at ${f}°: ${c} point${c > 1 ? 's' : ''}.`, A.arr('degrees', D, { hl: { ...Object.fromEntries(o.map((x, k) => [k, x ? 'ok' : ''])), [i]: 'cur' } }), A.vars({ best: b })); }); A.step(`${b + h} visible at once.`, A.text('Result', b + h, 'ok'));
}
A.scenario('Across the zero direction', 'angle 100', () => run([[0, 2], [0, 0], [2, 1], [1, 3]], 100, [1, 1]));
""",
        ),
        dict(
            name='Sort angles and slide around',
            idea='Turn points into directions, sort them, and slide a window of the viewing angle around the full circle.',
            approach=r"""
**Directions on a circle.** `atan2` gives the direction of each point; points at the location are counted apart. Sort the directions and append each again plus 360°, so that a window may cross the zero direction. For each left end, extend the right end as long as the difference is at most `angle` (plus a tiny tolerance for rounding).

* Time: **O(n log n)** — sorting.
* Space: **O(n)** — the directions.
""",
            code=r"""
class MaxVisiblePoints {
public:
    int visiblePoints(const std::vector<std::vector<int>>& points, int angle, const std::vector<int>& location) {
        int here = 0, n = 0, best = 0;
        std::vector<double> d(2 * points.size());
        for (const std::vector<int>& p : points) {
            int dx = p[0] - location[0], dy = p[1] - location[1];
            if (dx == 0 && dy == 0) ++here;
            else d[n++] = std::atan2(dy, dx) * 180 / std::acos(-1.0);
        }
        std::sort(d.begin(), d.begin() + n);
        for (int i = 0; i < n; ++i) d[n + i] = d[i] + 360;
        for (int from = 0, to = 0; from < n; ++from) {
            while (to < 2 * n && d[to] - d[from] <= angle + 1e-9) ++to;
            best = std::max(best, to - from);
        }
        return best + here;
    }
};
""",
            trace=r"""
function run(P, ang, L) {
  let h = 0; const D = []; P.forEach(([x, y]) => (x === L[0] && y === L[1] ? h++ : D.push(Math.round(Math.atan2(y - L[1], x - L[0]) * 1800 / Math.PI) / 10))); A.step(`You stand at (${L}). ${h ? `${h} point${h > 1 ? 's are' : ' is'} right here.` : ''}`, A.arr('points', P.map(p => `(${p})`), { noIdx: true })); D.sort((a, b) => a - b); A.step('Directions of the others, sorted.', A.arr('degrees', D)); const n = D.length, E = [...D, ...D.map(x => x + 360)]; A.step('Append every direction plus 360, to go around the circle.', A.arr('degrees', E)); let b = 0, t = 0; for (let f = 0; f < n; f++) { while (t < 2 * n && E[t] - E[f] <= ang + 1e-9) t++; b = Math.max(b, t - f); A.step(`From ${E[f]}° to ${Math.round((E[f] + ang) * 10) / 10}°: ${t - f} point${t - f > 1 ? 's' : ''}.`, A.arr('degrees', E, { range: [f, t - 1] }), A.vars({ best: b })); } A.step(`${b}${h ? ` + ${h}` : ''} visible at once.`, A.text('Result', b + h, 'ok'));
}
A.scenario('One point right here', 'angle 90', () => run([[2, 1], [2, 2], [3, 4], [1, 1]], 90, [1, 1]));
A.scenario('Across the zero direction', 'angle 100', () => run([[0, 2], [0, 0], [2, 1], [1, 3]], 100, [1, 1]));
""",
        ),
    ],
)
