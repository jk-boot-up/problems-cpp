"""56. Merge Intervals"""

PROBLEM = dict(
    num=56,
    slug='merge-intervals',
    title='Merge Intervals',
    diff='Medium',
    topic='Intervals',
    spec=r"""
Given an array of `intervals` where `intervals[i] = [start, end]`, merge all overlapping intervals and return the
non-overlapping intervals that cover exactly the same ranges.

**Example 1**
```
Input:  [[1,3],[2,6],[8,10],[15,18]]
Output: [[1,6],[8,10],[15,18]]
```

**Example 2**
```
Input:  [[1,4],[4,5]]
Output: [[1,5]]   (touching intervals overlap)
```

**Constraints**
* `1 <= intervals.length <= 10^4`; `0 <= start <= end <= 10^4`
""",
    test=r"""
static MergeIntervals solution;

TEST(example1) { expectEqual({{1, 6}, {8, 10}, {15, 18}}, solution.merge({{1, 3}, {2, 6}, {8, 10}, {15, 18}})); }

TEST(touching) { expectEqual({{1, 5}}, solution.merge({{1, 4}, {4, 5}})); }

TEST(unsortedAndNested) { expectEqual({{0, 5}}, solution.merge({{2, 3}, {0, 5}, {1, 4}})); }
""",
    versions=[
        dict(
            name='Insert one after the other',
            idea='Keep a sorted list of separate intervals and merge each new one into it.',
            approach=r"""
**Insert interval, repeated.** For a new interval, copy all intervals that end before it, absorb all that overlap, and then copy the rest. The list stays sorted and without overlaps, so no sorting is needed in advance.

* Time: **O(n²)** — each insertion goes through the whole list.
* Space: **O(n)** — the list.
""",
            code=r"""
class MergeIntervals {
public:
    std::vector<std::vector<int>> merge(const std::vector<std::vector<int>>& intervals) {
        std::vector<std::vector<int>> merged;
        for (const std::vector<int>& interval : intervals) merged = insert(merged, interval[0], interval[1]);
        return merged;
    }

private:
    std::vector<std::vector<int>> insert(const std::vector<std::vector<int>>& list, int start, int end) {
        std::vector<std::vector<int>> before;
        std::vector<std::vector<int>> after;
        for (const std::vector<int>& other : list) {
            if (other[1] < start) before.push_back(other);
            else if (other[0] > end) after.push_back(other);
            else {
                start = std::min(start, other[0]);
                end = std::max(end, other[1]);
            }
        }
        before.push_back({start, end});
        before.insert(before.end(), after.begin(), after.end());
        return before;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(I) {
  let L = []; const F = x => x.map(([a, b]) => `${a}–${b}`); A.step('Begin with an empty list.', A.arr('intervals', F(I)), A.arr('merged', [], { noIdx: true })); I.forEach(([a, b], i) => { let s = a, e = b; const O = L.filter(x => x[1] >= a && x[0] <= b); L.forEach(x => { if (x[1] >= s && x[0] <= e) { s = Math.min(s, x[0]); e = Math.max(e, x[1]); } }); const N = [...L.filter(x => x[1] < s), [s, e], ...L.filter(x => x[0] > e)]; A.step(O.length ? `${a} to ${b} overlaps ${F(O).join(' and ')}: merge to ${s} to ${e}.` : `${a} to ${b} overlaps nothing: insert it at its place.`, A.arr('intervals', F(I), { hl: { [i]: 'cur' } }), A.arr('merged', F(N), { noIdx: true, hl: { [N.findIndex(x => x[0] === s)]: 'ok' } })); L = N; }); A.step(`${L.length} intervals remain.`, A.arr('Result', F(L), { noIdx: true }));
}
A.scenario('Two overlaps', '[[1,3],[2,6],[8,10],[15,18]]', () => run([[1, 3], [2, 6], [8, 10], [15, 18]]));
A.scenario('Unsorted and nested', '[[2,3],[0,5],[1,4],[6,7]]', () => run([[2, 3], [0, 5], [1, 4], [6, 7]]));
""",
        ),
        dict(
            name='Sort, then sweep',
            idea='Sort by start; each interval either overlaps the last merged one (extend it) or starts a new one.',
            approach=r"""
**Sort and sweep.** Sort by start. Keep the last merged interval; if the next start is `<=` its end, extend the end to the
maximum of both ends. Otherwise append the next interval as a new merged interval.

* Time: **O(n log n)** — sorting; the sweep is linear.
* Space: **O(n)** — the output (plus the sort's stack).
""",
            code=r"""
class MergeIntervals {
public:
    std::vector<std::vector<int>> merge(const std::vector<std::vector<int>>& intervals) {
        std::vector<std::vector<int>> sorted = intervals;
        std::stable_sort(sorted.begin(), sorted.end(),
                         [](const std::vector<int>& a, const std::vector<int>& b) { return a[0] < b[0]; });
        std::vector<std::vector<int>> out;
        for (const std::vector<int>& cur : sorted) {
            if (!out.empty() && cur[0] <= out.back()[1]) {
                out.back()[1] = std::max(out.back()[1], cur[1]);
            } else {
                out.push_back({cur[0], cur[1]});
            }
        }
        return out;
    }
};
""",
            trace=r"""
function run(iv) {
  const s = iv.map(x => x.slice()).sort((a, b) => a[0] - b[0]), out = [];
  const lab = a => a.map(x => `[${x[0]},${x[1]}]`);
  A.step('Sort the intervals by start.', A.arr('input', lab(iv)), A.arr('sorted', lab(s)));
  s.forEach((c, i) => {
    const last = out[out.length - 1];
    if (last && c[0] <= last[1]) { const old = last[1]; last[1] = Math.max(last[1], c[1]); A.step(`[${c}] starts at ${c[0]}, which is at most the last end ${old}, so they overlap. Extend the end to ${last[1]}.`, A.arr('sorted', lab(s), { hl: { [i]: 'cur' } }), A.arr('merged', lab(out), { hl: { [out.length - 1]: 'sel' } })); }
    else { out.push(c.slice()); A.step(last ? `[${c}] starts after ${last[1]}, so there is no overlap. Start a new interval.` : `Start with [${c}].`, A.arr('sorted', lab(s), { hl: { [i]: 'cur' } }), A.arr('merged', lab(out), { hl: { [out.length - 1]: 'ok' } })); }
  });
  A.step(`Merged: ${lab(out).join(' ')}.`, A.arr('merged', lab(out), { hl: out.map((_, i) => [i, 'ok']) }));
}
A.scenario('Classic', '[[1,3],[2,6],[8,10],[15,18]]', () => run([[1, 3], [2, 6], [8, 10], [15, 18]]));
A.scenario('Unsorted and nested', '[[2,3],[0,5],[1,4],[6,7]]', () => run([[2, 3], [0, 5], [1, 4], [6, 7]]));
""",
        ),
    ],
)
