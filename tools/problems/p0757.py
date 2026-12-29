"""757. Set Intersection Size At Least Two"""

PROBLEM = dict(
    num=757,
    slug='set-intersection-size-at-least-two',
    title='Set Intersection Size At Least Two',
    diff='Hard',
    topic='Intervals',
    spec=r"""
Return the smallest size of a set of integers that contains at least two numbers from each interval `[start, end]`.

**Example**
```
[[1,3],[3,7],[8,9]]       → 5
[[1,3],[1,4],[2,5],[3,5]] → 3
[[1,2],[2,3],[2,4],[4,5]] → 5
```

**Constraints**
* up to `3000` intervals
""",
    test=r"""
static IntersectionSizeTwo solution;

TEST(examples) {
    expectEqual(5, solution.intersectionSizeTwo({{1, 3}, {3, 7}, {8, 9}}));
    expectEqual(3, solution.intersectionSizeTwo({{1, 3}, {1, 4}, {2, 5}, {3, 5}}));
    expectEqual(5, solution.intersectionSizeTwo({{1, 2}, {2, 3}, {2, 4}, {4, 5}}));
    expectEqual(2, solution.intersectionSizeTwo({{0, 1}}));
}
""",
    versions=[
        dict(
            name='Go backwards by start',
            idea='Count how many points each interval still needs, from the last start to the first.',
            approach=r"""
**Open demand.** Sort by start, falling. Each interval still needs a number of points (0, 1 or 2). Take the smallest integers from its start on, as many as needed, and reduce the demand of all remaining intervals that contain them.

* Time: **O(n²)** — every chosen interval looks at all remaining ones.
* Space: **O(n)** — the demands.
""",
            code=r"""
class IntersectionSizeTwo {
public:
    int intersectionSizeTwo(const std::vector<std::vector<int>>& intervals) {
        std::vector<std::vector<int>> sorted = intervals;
        std::stable_sort(sorted.begin(), sorted.end(), [](const std::vector<int>& a, const std::vector<int>& b) {
            return a[0] != b[0] ? b[0] < a[0] : a[1] < b[1];
        });
        std::vector<int> needed(sorted.size(), 2);
        int size = 0;
        for (int i = 0; i < std::ssize(sorted); ++i) {
            int amount = needed[i];
            size += amount;
            for (int point = sorted[i][0]; point < sorted[i][0] + amount; ++point)
                for (int j = i; j < std::ssize(sorted); ++j)
                    if (needed[j] > 0 && point <= sorted[j][1]) --needed[j];
        }
        return size;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(I) {
  const S = I.slice().sort((a, b) => b[0] - a[0] || a[1] - b[1]), L = S.map(x => x.join('–')), N = S.map(() => 2), P = []; A.step('Sort by start, the last one first.', A.arr('sorted', L, { noIdx: true }), A.arr('still needed', N, { noIdx: true })); S.forEach(([a], i) => { const k = N[i], Q = []; for (let p = a; p < a + k; p++) { P.push(p); Q.push(p); for (let j = i; j < S.length; j++) if (N[j] && p <= S[j][1]) N[j]--; } A.step(k ? `${L[i]} needs ${k}: take ${Q.join(' and ')}.` : `${L[i]} is satisfied.`, A.arr('sorted', L, { noIdx: true, hl: { [i]: 'cur' } }), A.arr('still needed', N, { noIdx: true, hl: { [i]: 'cur' } }), A.arr('points', P, { noIdx: true })); }); A.step(`${P.length} points.`, A.text('Result', P.length, 'ok'));
}
A.scenario('One shared point', '3 intervals', () => run([[1, 3], [3, 7], [8, 9]]));
""",
        ),
        dict(
            name='Remember the two largest points',
            idea='In the order of the ends, always choose points as far to the right as possible.',
            approach=r"""
**Greedy by end.** Sort by end; for equal ends, larger starts first, since they are harder to satisfy. Only the two largest chosen points matter for later intervals. If both lie inside, nothing is needed. If one does, add the end. If none does, add `end - 1` and `end`: these help the following intervals most.

* Time: **O(n log n)** — sorting.
* Space: **O(n)** — the sorted copy.
""",
            code=r"""
class IntersectionSizeTwo {
public:
    int intersectionSizeTwo(const std::vector<std::vector<int>>& intervals) {
        std::vector<std::vector<int>> sorted = intervals;
        std::stable_sort(sorted.begin(), sorted.end(), [](const std::vector<int>& a, const std::vector<int>& b) {
            return a[1] != b[1] ? a[1] < b[1] : b[0] < a[0];
        });
        int size = 0, second = -1, last = -1;
        for (const std::vector<int>& interval : sorted) {
            if (interval[0] <= second) continue;
            if (interval[0] <= last) {
                ++size;
                second = last;
            } else {
                size += 2;
                second = interval[1] - 1;
            }
            last = interval[1];
        }
        return size;
    }
};
""",
            trace=r"""
function run(I) {
  const S = I.slice().sort((a, b) => a[1] - b[1] || b[0] - a[0]), L = S.map(x => x.join('–')), P = []; A.step('The intervals.', A.arr('intervals', I.map(x => x.join('–')), { noIdx: true })); A.step('Sort by end; for equal ends, larger starts first.', A.arr('sorted', L, { noIdx: true })); S.forEach(([a, b], i) => { const n = P.filter(p => p >= a).length, k = P.length; if (n === 1) P.push(b); else if (!n) P.push(b - 1, b); A.step(n > 1 ? `${L[i]} already contains two points.` : n ? `${L[i]} contains only ${P[k - 1]}: add ${b}.` : `${L[i]} contains no point: add ${b - 1} and ${b}.`, A.arr('sorted', L, { noIdx: true, hl: { [i]: 'cur' } }), A.arr('points', P, { noIdx: true, hl: Object.fromEntries(P.map((p, j) => [j, j >= k ? 'ok' : p >= a ? 'alt' : ''])) })); }); A.step(`${P.length} points.`, A.text('Result', P.length, 'ok'));
}
A.scenario('One shared point', '3 intervals', () => run([[1, 3], [3, 7], [8, 9]]));
A.scenario('Many overlaps', '4 intervals', () => run([[1, 3], [1, 4], [2, 5], [3, 5]]));
""",
        ),
    ],
)
