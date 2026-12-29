"""2948. Make Lexicographically Smallest Array by Swapping Elements"""

PROBLEM = dict(
    num=2948,
    slug='make-lexicographically-smallest-array-by-swapping-elements',
    title='Make Lexicographically Smallest Array by Swapping Elements',
    diff='Medium',
    topic='Sorting',
    spec=r"""
You may swap `nums[i]` and `nums[j]` if they differ by at most `limit`, any number of times. Return the smallest array (compared from the left) you can reach.

**Example**
```
[1,5,3,9,8], limit = 2       → [1,3,5,8,9]
[1,7,6,18,2,1], limit = 3    → [1,6,7,18,1,2]
[1,7,28,19,10], limit = 3    → [1,7,28,19,10]
```

**Constraints**
* `1 <= nums.length <= 10^5`, `1 <= nums[i], limit <= 10^9`
""",
    test=r"""
static SmallestArrayBySwapping solution;

TEST(examples) {
    expectEqual({1, 3, 5, 8, 9}, solution.lexicographicallySmallestArray({1, 5, 3, 9, 8}, 2));
    expectEqual({1, 6, 7, 18, 1, 2}, solution.lexicographicallySmallestArray({1, 7, 6, 18, 2, 1}, 3));
    expectEqual({1, 7, 28, 19, 10}, solution.lexicographicallySmallestArray({1, 7, 28, 19, 10}, 3));
    expectEqual({5}, solution.lexicographicallySmallestArray({5}, 1));
}
""",
    versions=[
        dict(
            name='Repeated allowed swaps',
            idea='Swap a pair whenever that moves a smaller value to the left, until nothing changes.',
            approach=r"""
**Bubble towards the best.** Compare all pairs `i < j`; if `nums[i] > nums[j]` and the swap is allowed, do it. When a full round changes nothing, every group is sorted within its positions.

* Time: **O(n³)** — up to n rounds over all pairs.
* Space: **O(1)** — besides the copy that is returned.
""",
            code=r"""
class SmallestArrayBySwapping {
public:
    std::vector<int> lexicographicallySmallestArray(const std::vector<int>& nums, int limit) {
        std::vector<int> a = nums;
        for (bool changed = true; changed;) {
            changed = false;
            for (int i = 0; i < std::ssize(a); ++i) {
                for (int j = i + 1; j < std::ssize(a); ++j) {
                    if (a[i] <= a[j] || a[i] - a[j] > limit) continue;
                    std::swap(a[i], a[j]);
                    changed = true;
                }
            }
        }
        return a;
    }
};
""",
            tc='exp',
            sc='1',
            trace=r"""
function run(a, L) {
  a = a.slice(); A.step(`Swap larger values to the right when they differ by at most ${L}.`, A.arr('nums', a)); for (let ch = true, r = 1; ch; r++) { ch = false; for (let i = 0; i < a.length; i++) for (let j = i + 1; j < a.length; j++) if (a[i] > a[j] && a[i] - a[j] <= L) { [a[i], a[j]] = [a[j], a[i]]; ch = true; A.step(`Round ${r}: swap ${a[j]} and ${a[i]}.`, A.arr('nums', a, { hl: { [i]: 'ok', [j]: 'cur' } })); } A.step(ch ? `Round ${r} changed something: go again.` : `Round ${r} changed nothing.`, A.arr('nums', a)); } A.step('Done.', A.arr('Result', a));
}
A.scenario('Mixed positions', '[1,7,6,18,2,1], limit = 3', () => run([1, 7, 6, 18, 2, 1], 3));
""",
        ),
        dict(
            name='Sort and cut into groups',
            idea='In sorted order, values belong to one group as long as neighbours differ by at most the limit; each group can be arranged freely.',
            approach=r"""
**Groups of exchangeable values.** Chains of allowed swaps connect all values of a group, so inside its positions any order is possible. Sort the indices by value and cut where the gap exceeds the limit. For each group, sort its positions and give them the values in
ascending order.

* Time: **O(n log n)** — sorting values, and positions within groups.
* Space: **O(n)** — the index order.
""",
            code=r"""
class SmallestArrayBySwapping {
public:
    std::vector<int> lexicographicallySmallestArray(const std::vector<int>& nums, int limit) {
        int n = std::ssize(nums);
        std::vector<int> byValue(n);
        for (int i = 0; i < n; ++i) byValue[i] = i;
        std::stable_sort(byValue.begin(), byValue.end(), [&](int a, int b) { return nums[a] < nums[b]; });
        std::vector<int> out(n);
        for (int from = 0, to; from < n; from = to) {
            to = from + 1;
            while (to < n && nums[byValue[to]] - nums[byValue[to - 1]] <= limit) ++to;
            std::vector<int> places = std::vector<int>(byValue.begin() + from, byValue.begin() + to);
            std::sort(places.begin(), places.end());
            for (int k = from; k < to; ++k) out[places[k - from]] = nums[byValue[k]];
        }
        return out;
    }
};
""",
            trace=r"""
function run(a, L) {
  const ix = a.map((_, i) => i).sort((x, y) => a[x] - a[y] || x - y), out = a.map(() => ''); A.step('Sort the values and remember where each came from.', A.arr('nums', a), A.arr('sorted values', ix.map(i => a[i])), A.arr('their positions', ix));
  for (let f = 0, t; f < a.length; f = t) { t = f + 1; while (t < a.length && a[ix[t]] - a[ix[t - 1]] <= L) t++; const P = ix.slice(f, t).sort((x, y) => x - y); A.step(`{${ix.slice(f, t).map(i => a[i])}} is one group${t < a.length ? `: the next value, ${a[ix[t]]}, is more than ${L} away` : ''}.`, A.arr('nums', a, { hl: Object.fromEntries(P.map(p => [p, 'cur'])) }), A.arr('sorted values', ix.map(i => a[i]), { range: [f, t - 1] })); P.forEach((p, k) => (out[p] = a[ix[f + k]])); A.step(`Put them in ascending order into positions ${P.join(', ')}.`, A.arr('nums', a), A.arr('result', out, { hl: Object.fromEntries(P.map(p => [p, 'ok'])) })); }
  A.step('Every group is in its best order.', A.arr('Result', out));
}
A.scenario('Two groups', '[1,5,3,9,8], limit = 2', () => run([1, 5, 3, 9, 8], 2));
A.scenario('Mixed positions', '[1,7,6,18,2,1], limit = 3', () => run([1, 7, 6, 18, 2, 1], 3));
""",
        ),
    ],
)
