"""939. Minimum Area Rectangle"""

PROBLEM = dict(
    num=939,
    slug='minimum-area-rectangle',
    title='Minimum Area Rectangle',
    diff='Medium',
    topic='Hashmap',
    spec=r"""
Return the smallest area of a rectangle with sides parallel to the axes whose four corners are in `points`, or 0 if there is none.

**Example**
```
[[1,1],[1,3],[3,1],[3,3],[2,2]]       → 4
[[1,1],[1,3],[3,1],[3,3],[4,1],[4,3]] → 2
```

**Constraints**
* up to `500` points, `0 <= x, y <= 4 * 10^4`
""",
    test=r"""
static MinimumAreaRectangle solution;

TEST(examples) {
    expectEqual(4, solution.minAreaRect({{1, 1}, {1, 3}, {3, 1}, {3, 3}, {2, 2}}));
    expectEqual(2, solution.minAreaRect({{1, 1}, {1, 3}, {3, 1}, {3, 3}, {4, 1}, {4, 3}}));
    expectEqual(0, solution.minAreaRect({{0, 0}, {1, 1}, {2, 2}}));
    expectEqual(1600000000, solution.minAreaRect({{0, 0}, {0, 40000}, {40000, 0}, {40000, 40000}}));
}
""",
    versions=[
        dict(
            name='Column by column',
            idea='For each pair of heights in a column, remember the last column that had the same pair.',
            approach=r"""
**Vertical sides.** Sort the points by x, then y. In every column, each pair of heights is a possible right side. If the same pair occurred before, the nearest earlier column gives the smallest rectangle for it.

* Time: **O(n²)** — pairs inside the columns, plus sorting.
* Space: **O(n²)** — the stored pairs in the worst case.
""",
            code=r"""
class MinimumAreaRectangle {
public:
    int minAreaRect(const std::vector<std::vector<int>>& points) {
        std::vector<std::vector<int>> p = points;
        std::sort(p.begin(), p.end());   // by x, then by y
        MyHashMap<long long, int> last;  // pair of y values -> x of the last column that has both
        int best = INT_MAX;
        for (int j = 0; j < std::ssize(p); ++j) {
            for (int i = j - 1; i >= 0 && p[i][0] == p[j][0]; --i) {
                long long pair = p[i][1] * 100'000LL + p[j][1];
                if (std::optional<int> before = last.get(pair)) {
                    best = std::min(best, (p[j][0] - *before) * (p[j][1] - p[i][1]));
                }
                last[pair] = p[j][0];
            }
        }
        return best == INT_MAX ? 0 : best;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(P) {
  const Q = P.slice().sort((a, b) => a[0] - b[0] || a[1] - b[1]), X = Math.max(...P.map(p => p[0])), Y = Math.max(...P.map(p => p[1])), G = [...Array(Y + 1)].map((_, r) => [...Array(X + 1)].map((_, c) => (P.some(p => p[0] === c && p[1] === Y - r) ? '●' : ''))), K = (x, y) => `${Y - y},${x}`, L = {}; let b = Infinity; A.step('Go through the columns from left to right.', A.grid('points', G)); Q.forEach(([x, y], j) => { for (let i = j - 1; i >= 0 && Q[i][0] === x; i--) { const k = `${Q[i][1]}–${y}`, o = L[k]; if (o !== undefined) b = Math.min(b, (x - o) * (y - Q[i][1])); A.step(o === undefined ? `Column ${x}: heights ${k} are new.` : `Column ${x}: heights ${k} were in column ${o} too, area ${(x - o) * (y - Q[i][1])}.`, A.grid('points', G, { hl: { [K(x, y)]: 'cur', [K(x, Q[i][1])]: 'cur', ...(o === undefined ? {} : { [K(o, y)]: 'ok', [K(o, Q[i][1])]: 'ok' }) } }), A.map('last column', { ...L, [k]: x }), A.vars({ best: b === Infinity ? '–' : b })); L[k] = x; } }); A.step('All columns are done.', A.grid('points', G)); A.step(`Smallest area: ${b === Infinity ? 0 : b}.`, A.text('Result', b === Infinity ? 0 : b, 'ok'));
}
A.scenario('Two sizes', '6 points', () => run([[1, 1], [1, 3], [3, 1], [3, 3], [4, 1], [4, 3]]));
""",
        ),
        dict(
            name='Two points as a diagonal',
            idea='Two points with different x and y fix a rectangle; look up the other two corners in a set.',
            approach=r"""
**Diagonals.** Store all points in a hash set as one number. For each pair that differs in both coordinates, the missing corners are `(x1, y2)` and `(x2, y1)`. If both exist, compare the area.

* Time: **O(n²)** — all pairs, with two lookups each.
* Space: **O(n)** — the set.
""",
            code=r"""
class MinimumAreaRectangle {
public:
    int minAreaRect(const std::vector<std::vector<int>>& points) {
        MyHashSet<int> set;
        for (const std::vector<int>& p : points) set.insert(p[0] * 40'001 + p[1]);
        int best = INT_MAX;
        for (int i = 0; i < std::ssize(points); ++i) {
            for (int j = i + 1; j < std::ssize(points); ++j) {
                const std::vector<int>& a = points[i];
                const std::vector<int>& b = points[j];
                int area = std::abs(a[0] - b[0]) * std::abs(a[1] - b[1]);
                if (area == 0 || area >= best) continue;
                if (set.contains(a[0] * 40'001 + b[1]) && set.contains(b[0] * 40'001 + a[1])) best = area;
            }
        }
        return best == INT_MAX ? 0 : best;
    }
};
""",
            trace=r"""
function run(P) {
  const X = Math.max(...P.map(p => p[0])), Y = Math.max(...P.map(p => p[1])), G = [...Array(Y + 1)].map((_, r) => [...Array(X + 1)].map((_, c) => (P.some(p => p[0] === c && p[1] === Y - r) ? '●' : ''))), K = (x, y) => `${Y - y},${x}`, H = (x, y) => P.some(p => p[0] === x && p[1] === y); let b = Infinity; A.step('Take two points as opposite corners.', A.grid('points', G)); for (let i = 0; i < P.length; i++) for (let j = i + 1; j < P.length; j++) { const [a, c] = P[i], [d, e] = P[j], s = Math.abs(a - d) * Math.abs(c - e); if (!s) continue; const o = H(a, e) && H(d, c), w = o && s < b; if (w) b = s; A.step(`(${a}, ${c}) and (${d}, ${e}): ${o ? `both other corners exist, area ${s}${w ? ', smallest so far' : ''}` : 'a corner is missing'}.`, A.grid('points', G, { hl: { [K(a, c)]: 'cur', [K(d, e)]: 'cur', [K(a, e)]: H(a, e) ? 'ok' : 'bad', [K(d, c)]: H(d, c) ? 'ok' : 'bad' } }), A.vars({ best: b === Infinity ? '–' : b })); } A.step(`Smallest area: ${b === Infinity ? 0 : b}.`, A.text('Result', b === Infinity ? 0 : b, 'ok'));
}
A.scenario('One rectangle', '5 points', () => run([[1, 1], [1, 3], [3, 1], [3, 3], [2, 2]]));
A.scenario('Two sizes', '6 points', () => run([[1, 1], [1, 3], [3, 1], [3, 3], [4, 1], [4, 3]]));
""",
        ),
    ],
)
