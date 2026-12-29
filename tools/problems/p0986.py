"""986. Interval List Intersections"""

PROBLEM = dict(
    num=986,
    slug='interval-list-intersections',
    title='Interval List Intersections',
    diff='Medium',
    topic='Two Pointers',
    spec=r"""
Two lists of closed intervals are each sorted and free of overlaps. Return the intersection of the two lists.

**Example**
```
A = [[0,2],[5,10],[13,23],[24,25]], B = [[1,5],[8,12],[15,24],[25,26]]
→ [[1,2],[5,5],[8,10],[15,23],[24,24],[25,25]]
```

**Constraints**
* up to `1000` intervals per list
""",
    test=r"""
static IntervalIntersections solution;

TEST(examples) {
    expectEqual(
        {{1, 2}, {5, 5}, {8, 10}, {15, 23}, {24, 24}, {25, 25}},
        solution.intervalIntersection({{0, 2}, {5, 10}, {13, 23}, {24, 25}}, {{1, 5}, {8, 12}, {15, 24}, {25, 26}}));
    expectEqual({}, solution.intervalIntersection({{1, 3}, {5, 9}}, {}));
    expectEqual({{3, 5}, {9, 10}}, solution.intervalIntersection({{1, 20}}, {{3, 5}, {9, 10}}));
}
""",
    versions=[
        dict(
            name='Compare all pairs',
            idea='Intersect every interval of one list with every interval of the other.',
            approach=r"""
**Brute force.** Because both lists are sorted, going through them in order also produces the intersections in order.

* Time: **O(m · n)** — all pairs.
* Space: **O(1)** — besides the output.
""",
            code=r"""
class IntervalIntersections {
public:
    std::vector<std::vector<int>> intervalIntersection(const std::vector<std::vector<int>>& firstList,
                                                       const std::vector<std::vector<int>>& secondList) {
        std::vector<std::vector<int>> out;
        for (const std::vector<int>& a : firstList) {
            for (const std::vector<int>& b : secondList) {
                int start = std::max(a[0], b[0]), end = std::min(a[1], b[1]);
                if (start <= end) out.push_back({start, end});
            }
        }
        return out;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(a, b) {
  const L = x => x.map(v => `${v[0]}–${v[1]}`), out = []; A.step('Check every pair.', A.arr('A', L(a)), A.arr('B', L(b)));
  a.forEach((x, i) => b.forEach((y, j) => { const s = Math.max(x[0], y[0]), e = Math.min(x[1], y[1]), ok = s <= e; if (ok) out.push(`${s}–${e}`); A.step(`${L(a)[i]} with ${L(b)[j]}: ${ok ? `${s}–${e}` : 'nothing'}.`, A.arr('A', L(a), { hl: { [i]: ok ? 'ok' : 'bad' } }), A.arr('B', L(b), { hl: { [j]: ok ? 'ok' : 'bad' } }), A.arr('intersections', out, { noIdx: true })); }));
  A.step(`${out.length} intersections.`, A.arr('Result', out, { noIdx: true }));
}
A.scenario('Three and three', 'short lists', () => run([[0, 2], [5, 10], [13, 23]], [[1, 5], [8, 12], [15, 24]]));
""",
        ),
        dict(
            name='Two pointers',
            idea='Intersect the two front intervals, then move past the one that ends first.',
            approach=r"""
**Compare the fronts.** Two intervals overlap in `[max(starts), min(ends)]` if that is not empty. The one that ends first cannot meet anything further in the other list, so advance it.

* Time: **O(m + n)** — every step finishes one interval.
* Space: **O(1)** — besides the output.
""",
            code=r"""
class IntervalIntersections {
public:
    std::vector<std::vector<int>> intervalIntersection(const std::vector<std::vector<int>>& firstList,
                                                       const std::vector<std::vector<int>>& secondList) {
        std::vector<std::vector<int>> out;
        for (int i = 0, j = 0; i < std::ssize(firstList) && j < std::ssize(secondList);) {
            int start = std::max(firstList[i][0], secondList[j][0]), end = std::min(firstList[i][1], secondList[j][1]);
            if (start <= end) out.push_back({start, end});
            if (firstList[i][1] < secondList[j][1]) ++i;
            else ++j;
        }
        return out;
    }
};
""",
            trace=r"""
function run(a, b) {
  const L = x => x.map(v => `${v[0]}–${v[1]}`), out = []; let i = 0, j = 0; A.step('Compare the first interval of each list.', A.arr('A', L(a)), A.arr('B', L(b)));
  while (i < a.length && j < b.length) { const s = Math.max(a[i][0], b[j][0]), e = Math.min(a[i][1], b[j][1]), ok = s <= e, mv = a[i][1] < b[j][1]; if (ok) out.push(`${s}–${e}`); A.step(`${L(a)[i]} and ${L(b)[j]} ${ok ? `share ${s}–${e}` : 'do not meet'}. ${mv ? 'A' : 'B'} ends first, so advance it.`, A.arr('A', L(a), { hl: { [i]: ok ? 'ok' : 'cur' } }), A.arr('B', L(b), { hl: { [j]: ok ? 'ok' : 'cur' } }), A.arr('intersections', out, { noIdx: true })); if (mv) i++; else j++; }
  A.step(`${out.length} intersections.`, A.arr('Result', out, { noIdx: true }));
}
A.scenario('LeetCode example', '4 and 4 intervals', () => run([[0, 2], [5, 10], [13, 23], [24, 25]], [[1, 5], [8, 12], [15, 24], [25, 26]]));
A.scenario('One long interval', '1 and 2 intervals', () => run([[1, 20]], [[3, 5], [9, 10]]));
""",
        ),
    ],
)
