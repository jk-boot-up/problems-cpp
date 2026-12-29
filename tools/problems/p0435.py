"""435. Non-overlapping Intervals"""

PROBLEM = dict(
    num=435,
    slug='non-overlapping-intervals',
    title='Non-overlapping Intervals',
    diff='Medium',
    topic='Intervals',
    spec=r"""
Return the minimum number of intervals to remove so the rest do not overlap (touching at an endpoint is fine).

**Example**
```
[[1,2],[2,3],[3,4],[1,3]] → 1
[[1,2],[1,2],[1,2]]       → 2
[[1,2],[2,3]]             → 0
```

**Constraints**
* `1 <= intervals.length <= 10^5`
""",
    test=r"""
static NonOverlappingIntervals solution;

TEST(examples) {
    expectEqual(1, solution.eraseOverlapIntervals({{1, 2}, {2, 3}, {3, 4}, {1, 3}}));
    expectEqual(2, solution.eraseOverlapIntervals({{1, 2}, {1, 2}, {1, 2}}));
    expectEqual(0, solution.eraseOverlapIntervals({{1, 2}, {2, 3}}));
}
""",
    versions=[
        dict(
            name='Longest chain of intervals',
            idea='Find how many intervals can stay, and remove the rest.',
            approach=r"""
**DP over sorted starts.** `keep[i]` is the largest number of non-overlapping intervals that ends with interval `i`. It extends the best earlier interval that ends before `i` begins. This is the pattern of the longest increasing subsequence.

* Time: **O(n²)** — each pair is compared once.
* Space: **O(n)** — one number per interval.
""",
            code=r"""
class NonOverlappingIntervals {
public:
    int eraseOverlapIntervals(const std::vector<std::vector<int>>& intervals) {
        std::vector<std::vector<int>> sorted = intervals;
        std::stable_sort(sorted.begin(), sorted.end(),
                         [](const std::vector<int>& a, const std::vector<int>& b) { return a[0] < b[0]; });
        int n = std::ssize(sorted), best = 0;
        std::vector<int> keep(n);
        for (int i = 0; i < n; ++i) {
            keep[i] = 1;
            for (int j = 0; j < i; ++j)
                if (sorted[j][1] <= sorted[i][0]) keep[i] = std::max(keep[i], keep[j] + 1);
            best = std::max(best, keep[i]);
        }
        return n - best;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(I) {
  I = I.slice().sort((a, b) => a[0] - b[0]); const n = I.length, K = new Array(n).fill(''), L = I.map(x => `${x[0]}–${x[1]}`); let b = 0; A.step('Sort by start.', A.arr('intervals', L)); for (let i = 0; i < n; i++) { let p = -1; const h = {}; for (let j = 0; j < i; j++) if (I[j][1] <= I[i][0]) { h[j] = 'sel'; if (p < 0 || K[j] > K[p]) p = j; } K[i] = p < 0 ? 1 : K[p] + 1; if (p >= 0) h[p] = 'ok'; b = Math.max(b, K[i]); A.step(p < 0 ? `${L[i]}: no earlier interval fits before it, chain 1.` : `${L[i]}: follows ${L[p]}, chain ${K[i]}.`, A.arr('intervals', L, { hl: { ...h, [i]: 'cur' } }), A.arr('keep', K, { hl: { [i]: 'cur' } })); } A.step(`${b} can stay, remove ${n - b}.`, A.text('Result', n - b, 'ok'));
}
A.scenario('One removal', '[[1,2],[2,3],[3,4],[1,3]]', () => run([[1, 2], [2, 3], [3, 4], [1, 3]]));
A.scenario('One long interval', '[[1,10],[2,3],[4,6],[5,8]]', () => run([[1, 10], [2, 3], [4, 6], [5, 8]]));
""",
        ),
        dict(
            name='Greedy by end',
            idea='Keep intervals that end earliest; every interval overlapping the last kept one must be removed.',
            approach=r"""
**Activity selection.** Sort by end. Keep an interval when it starts at or after the last kept end; otherwise remove it. Ending earliest
leaves the most room for the rest.

* Time: **O(n log n)** — sorting.
* Space: **O(log n)** — the sort's stack.
""",
            code=r"""
class NonOverlappingIntervals {
public:
    int eraseOverlapIntervals(const std::vector<std::vector<int>>& intervals) {
        std::vector<std::vector<int>> a = intervals;
        std::stable_sort(a.begin(), a.end(),
                         [](const std::vector<int>& a, const std::vector<int>& b) { return a[1] < b[1]; });
        int removed = 0, end = INT_MIN;
        for (const std::vector<int>& iv : a) {
            if (iv[0] >= end) end = iv[1];
            else ++removed;
        }
        return removed;
    }
};
""",
            trace=r"""
function run(iv) {
  const a = iv.map(x => x.slice()).sort((x, y) => x[1] - y[1]); let end = -Infinity, removed = 0;
  const lab = a.map(x => `[${x}]`), hl = {};
  A.step('Sort by end time and keep whatever ends first.', A.arr('intervals by end', lab));
  a.forEach((x, i) => {
    if (x[0] >= end) { end = x[1]; hl[i] = 'ok'; A.step(`[${x}] starts at or after ${end === x[1] ? 'the last kept end' : end}: keep it. New end: ${end}.`, A.arr('intervals by end', lab, { hl })); }
    else { removed++; hl[i] = 'bad'; A.step(`[${x}] overlaps the last kept interval: remove it.`, A.arr('intervals by end', lab, { hl }), A.vars({ removed })); }
  });
  A.step(`Remove ${removed}.`, A.text('Result', removed, 'ok'));
}
A.scenario('Classic', '[[1,2],[2,3],[3,4],[1,3]]', () => run([[1, 2], [2, 3], [3, 4], [1, 3]]));
""",
        ),
    ],
)
