"""57. Insert Interval"""

PROBLEM = dict(
    num=57,
    slug='insert-interval',
    title='Insert Interval',
    diff='Medium',
    topic='Intervals',
    spec=r"""
`intervals` is sorted by start and non-overlapping. Insert `newInterval` and merge where needed, so the result is still
sorted and non-overlapping. Return the result.

**Example 1**
```
Input:  intervals = [[1,3],[6,9]], newInterval = [2,5]
Output: [[1,5],[6,9]]
```

**Example 2**
```
Input:  intervals = [[1,2],[3,5],[6,7],[8,10],[12,16]], newInterval = [4,8]
Output: [[1,2],[3,10],[12,16]]
```

**Constraints**
* `0 <= intervals.length <= 10^4`; `0 <= start <= end <= 10^5`
""",
    test=r"""
static InsertInterval solution;

TEST(example1) { expectEqual({{1, 5}, {6, 9}}, solution.insert({{1, 3}, {6, 9}}, {2, 5})); }

TEST(mergesSeveral) {
    expectEqual({{1, 2}, {3, 10}, {12, 16}}, solution.insert({{1, 2}, {3, 5}, {6, 7}, {8, 10}, {12, 16}}, {4, 8}));
}

TEST(intoEmpty) { expectEqual({{5, 7}}, solution.insert({}, {5, 7})); }
""",
    versions=[
        dict(
            name='Append, sort and merge',
            idea='Treat the new interval like all others and merge everything.',
            approach=r"""
**Reduce to a known problem.** After adding the new interval, this is "Merge Intervals": sort by start and extend the last result while the next one overlaps. It does not use that the input is sorted.

* Time: **O(n log n)** — sorting.
* Space: **O(n)** — the extended list.
""",
            code=r"""
class InsertInterval {
public:
    std::vector<std::vector<int>> insert(std::vector<std::vector<int>> intervals, const std::vector<int>& newInterval) {
        intervals.push_back(newInterval);
        std::sort(intervals.begin(), intervals.end());
        std::vector<std::vector<int>> out;
        for (const std::vector<int>& x : intervals) {
            if (!out.empty() && out.back()[1] >= x[0]) out.back()[1] = std::max(out.back()[1], x[1]);
            else out.push_back(x);
        }
        return out;
    }
};
""",
            tc='nlogn',
            sc='n',
            trace=r"""
function run(I, w) {
  const L = v => v.map(x => `${x[0]}–${x[1]}`); let a = [...I, w]; A.step('Append the new interval.', A.arr('intervals', L(a), { hl: { [I.length]: 'alt' } })); a.sort((x, y) => x[0] - y[0]); A.step('Sort by start.', A.arr('intervals', L(a), { hl: { [a.indexOf(w)]: 'alt' } })); const O = []; a.forEach((x, i) => { const l = O.at(-1), o = l && l[1] >= x[0]; if (o) l[1] = Math.max(l[1], x[1]); else O.push(x.slice()); A.step(o ? `${L([x])[0]} overlaps: the last result is now ${L([l])[0]}.` : `${L([x])[0]} begins a new result.`, A.arr('intervals', L(a), { hl: { [i]: 'cur' } }), A.arr('merged', L(O), { hl: { [O.length - 1]: 'ok' } })); }); A.step('Done.', A.arr('Result', L(O)));
}
A.scenario('Joins several', 'new interval 4–8', () => run([[1, 2], [3, 5], [6, 7], [8, 10], [12, 16]], [4, 8]));
A.scenario('Joins none', 'new interval 4–5', () => run([[1, 3], [6, 9]], [4, 5]));
""",
        ),
        dict(
            name='Three-phase linear scan',
            idea='Copy intervals ending before the new one, merge every interval that overlaps it, then copy the rest.',
            approach=r"""
**Three phases.** (1) Copy intervals whose end is before the new start. (2) While an interval starts at or before the new end,
merge it in: `start = min`, `end = max`. Add the merged interval. (3) Copy the rest.

* Time: **O(n)** — one pass.
* Space: **O(n)** — the output.
""",
            code=r"""
class InsertInterval {
public:
    std::vector<std::vector<int>> insert(const std::vector<std::vector<int>>& intervals,
                                         const std::vector<int>& newInterval) {
        std::vector<std::vector<int>> out;
        int i = 0, n = std::ssize(intervals), start = newInterval[0], end = newInterval[1];
        while (i < n && intervals[i][1] < start) out.push_back(intervals[i++]);
        while (i < n && intervals[i][0] <= end) {
            start = std::min(start, intervals[i][0]);
            end = std::max(end, intervals[i][1]);
            ++i;
        }
        out.push_back({start, end});
        while (i < n) out.push_back(intervals[i++]);
        return out;
    }
};
""",
            trace=r"""
function run(iv, nw) {
  const lab = a => a.map(x => `[${x[0]},${x[1]}]`), out = [];
  let i = 0, s = nw[0], e = nw[1];
  A.step(`Insert [${nw}]. Phase 1: copy intervals that end before ${s}.`, A.arr('intervals', lab(iv)), A.vars({ newStart: s, newEnd: e }));
  while (i < iv.length && iv[i][1] < s) { out.push(iv[i]); A.step(`[${iv[i]}] ends before ${s}. Copy it unchanged.`, A.arr('intervals', lab(iv), { hl: { [i]: 'ok' } }), A.arr('result', lab(out))); i++; }
  while (i < iv.length && iv[i][0] <= e) { s = Math.min(s, iv[i][0]); e = Math.max(e, iv[i][1]); A.step(`Phase 2: [${iv[i]}] overlaps, so absorb it. The merged interval is now [${s},${e}].`, A.arr('intervals', lab(iv), { hl: { [i]: 'sel' } }), A.vars({ newStart: s, newEnd: e })); i++; }
  out.push([s, e]);
  A.step(`Add the merged interval [${s},${e}].`, A.arr('result', lab(out), { hl: { [out.length - 1]: 'alt' } }));
  while (i < iv.length) { out.push(iv[i]); i++; }
  A.step('Phase 3: copy the remaining intervals.', A.arr('result', lab(out), { hl: out.map((_, t) => [t, 'ok']) }));
}
A.scenario('Merge several', 'intervals = [[1,2],[3,5],[6,7],[8,10],[12,16]], new = [4,8]', () => run([[1, 2], [3, 5], [6, 7], [8, 10], [12, 16]], [4, 8]));
A.scenario('Simple overlap', 'intervals = [[1,3],[6,9]], new = [2,5]', () => run([[1, 3], [6, 9]], [2, 5]));
""",
        ),
    ],
)
