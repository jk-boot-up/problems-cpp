"""1288. Remove Covered Intervals"""

PROBLEM = dict(
    num=1288,
    slug='remove-covered-intervals',
    title='Remove Covered Intervals',
    diff='Medium',
    topic='Intervals',
    spec=r"""
Interval `[a,b)` is covered by `[c,d)` if `c <= a` and `b <= d`. Remove all covered intervals and return how many are left. All intervals are different.

**Example**
```
[[1,4],[3,6],[2,8]] → 2
[[1,4],[2,3]]       → 1
```

**Constraints**
* `1 <= n <= 1000`
""",
    test=r"""
static CoveredIntervals solution;

TEST(examples) {
    expectEqual(2, solution.removeCoveredIntervals({{1, 4}, {3, 6}, {2, 8}}));
    expectEqual(1, solution.removeCoveredIntervals({{1, 4}, {2, 3}}));
    expectEqual(1, solution.removeCoveredIntervals({{1, 2}, {1, 4}, {3, 4}}));
    expectEqual(2, solution.removeCoveredIntervals({{1, 3}, {3, 5}}));
}
""",
    versions=[
        dict(
            name='Compare all pairs',
            idea='Look for a covering interval for each one.',
            approach=r"""
**Brute force.** Since all intervals are different, two of them never cover each other.

* Time: **O(n²)** — all pairs.
* Space: **O(1)**
""",
            code=r"""
class CoveredIntervals {
public:
    int removeCoveredIntervals(const std::vector<std::vector<int>>& intervals) {
        int left = 0;
        for (const std::vector<int>& a : intervals) {
            bool covered = false;
            for (const std::vector<int>& b : intervals) covered |= a != b && b[0] <= a[0] && a[1] <= b[1];
            if (!covered) ++left;
        }
        return left;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(I) {
  const L = I.map(x => `${x[0]}–${x[1]}`); let c = 0; A.step('Who covers whom?', A.arr('intervals', L)); I.forEach((a, i) => { const j = I.findIndex((b, k) => k !== i && b[0] <= a[0] && a[1] <= b[1]); if (j < 0) c++; A.step(j < 0 ? `${L[i]} is not covered.` : `${L[i]} is covered by ${L[j]}.`, A.arr('intervals', L, { hl: { [i]: j < 0 ? 'ok' : 'bad', [j]: 'alt' } }), A.vars({ left: c })); }); A.step(`${c} interval${c > 1 ? 's' : ''} left.`, A.text('Result', c, 'ok'));
}
A.scenario('One is covered', '3 intervals', () => run([[1, 4], [3, 6], [2, 8]]));
""",
        ),
        dict(
            name='Sort, then one pass',
            idea='With rising starts, an interval is covered exactly if its end is not beyond the farthest end so far.',
            approach=r"""
**Order of sorting.** Sort by start; for equal starts, the longer interval comes first, because it covers the others. Then each interval that ends later than all before it is not covered.

* Time: **O(n log n)** — sorting.
* Space: **O(n)** — the sorted copy.
""",
            code=r"""
class CoveredIntervals {
public:
    int removeCoveredIntervals(const std::vector<std::vector<int>>& intervals) {
        std::vector<std::vector<int>> sorted = intervals;
        std::stable_sort(sorted.begin(), sorted.end(), [](const std::vector<int>& a, const std::vector<int>& b) {
            return a[0] != b[0] ? a[0] < b[0] : b[1] < a[1];
        });
        int left = 0, end = 0;
        for (const std::vector<int>& interval : sorted) {
            if (interval[1] <= end) continue;
            end = interval[1];
            ++left;
        }
        return left;
    }
};
""",
            trace=r"""
function run(I) {
  const L = J => J.map(x => `${x[0]}–${x[1]}`), S = I.slice().sort((a, b) => a[0] - b[0] || b[1] - a[1]), h = {}; let c = 0, e = 0; A.step('The intervals.', A.arr('intervals', L(I))); A.step('Sort by start; for equal starts, the longer one first.', A.arr('sorted', L(S))); S.forEach((x, i) => { const o = x[1] > e; if (o) { e = x[1]; c++; } h[i] = o ? 'ok' : 'bad'; A.step(o ? `${L([x])}: reaches farther than all before, stays.` : `${L([x])}: ends within ${e}, covered.`, A.arr('sorted', L(S), { hl: h }), A.vars({ 'farthest end': e, left: c })); }); A.step(`${c} interval${c > 1 ? 's' : ''} left.`, A.text('Result', c, 'ok'));
}
A.scenario('One is covered', '3 intervals', () => run([[1, 4], [3, 6], [2, 8]]));
A.scenario('Equal starts', '4 intervals', () => run([[1, 2], [1, 4], [3, 4], [2, 7]]));
""",
        ),
    ],
)
