"""90. Subsets II"""

PROBLEM = dict(
    num=90,
    slug='subsets-ii',
    title='Subsets II',
    diff='Medium',
    topic='Backtracking',
    spec=r"""
`nums` may contain duplicates. Return all **distinct** subsets, in any order.

**Example**
```
[1,2,2] → [[],[1],[1,2],[1,2,2],[2],[2,2]]
```

**Constraints**
* `1 <= nums.length <= 10`
""",
    test=r"""
static SubsetsII solution;

TEST(duplicates) { expectEqual({{}, {1}, {1, 2}, {1, 2, 2}, {2}, {2, 2}}, solution.subsetsWithDup({1, 2, 2})); }

TEST(single) { expectEqual({{}, {0}}, solution.subsetsWithDup({0})); }
""",
    versions=[
        dict(
            name='All selections and a set',
            idea='Build every subset as bits and drop repeated ones.',
            approach=r"""
**Subsets with deduplication.** After sorting, equal subsets look the same, so a hash set recognizes them. The found subsets are sorted at the end, which gives the usual order: shorter ones before their extensions.

* Time: **O(n · 2ⁿ · n)** — all subsets, plus sorting them.
* Space: **O(n · 2ⁿ)** — the set with all subsets.
""",
            code=r"""
class SubsetsII {
public:
    std::vector<std::vector<int>> subsetsWithDup(std::vector<int> nums) {
        std::sort(nums.begin(), nums.end());
        int n = std::ssize(nums);
        MyHashSet<std::vector<int>> seen;
        std::vector<std::vector<int>> out;
        for (int mask = 0; mask < 1 << n; ++mask) {
            std::vector<int> subset;
            for (int i = 0; i < n; ++i)
                if (mask >> i & 1) subset.push_back(nums[i]);
            if (seen.insert(subset)) out.push_back(subset);
        }
        std::sort(out.begin(), out.end());  // vectors are compared number by number
        return out;
    }
};
""",
            tc='exp',
            sc='exp',
            trace=r"""
function run(a) {
  a = a.slice().sort((x, y) => x - y); const n = a.length, O = []; A.step(`Sorted: ${2 ** n} selections.`, A.arr('nums', a)); for (let m = 0; m < 2 ** n; m++) { const I = [...Array(n).keys()].filter(i => (m >> i) & 1), s = `[${I.map(i => a[i])}]`, o = !O.includes(s); if (o) O.push(s); A.step(`${s}: ${o ? 'new' : 'already in the set'}.`, A.arr('nums', a, { hl: Object.fromEntries(I.map(i => [i, o ? 'ok' : 'bad'])) }), A.arr('set', O, { noIdx: true })); } const K = O.map(s => JSON.parse(s)).sort((x, y) => { for (let i = 0; i < Math.min(x.length, y.length); i++) if (x[i] !== y[i]) return x[i] - y[i]; return x.length - y.length; }); A.step('Sort the subsets.', A.arr('Result', K.map(s => `[${s}]`), { noIdx: true }));
}
A.scenario('One repeated number', '[1,2,2]', () => run([1, 2, 2]));
A.scenario('Two repeated numbers', '[1,1,2,2]', () => run([1, 1, 2, 2]));
""",
        ),
        dict(
            name='Sorted backtracking with skips',
            idea='Sort, then at each depth skip a value equal to the previous one tried at that same depth.',
            approach=r"""
**Skip duplicate branches.** Sort. In the loop at a given depth, skip `i > start` with `nums[i] == nums[i-1]`: that choice would
start a branch identical to the one just explored.

* Time: **O(n · 2ⁿ)** — at most 2ⁿ subsets, each copied in O(n).
* Space: **O(n)** — the recursion depth.
""",
            code=r"""
class SubsetsII {
public:
    std::vector<std::vector<int>> subsetsWithDup(const std::vector<int>& nums) {
        std::vector<int> a = nums;
        std::sort(a.begin(), a.end());
        std::vector<std::vector<int>> out;
        std::vector<int> path;
        backtrack(a, 0, path, out);
        return out;
    }

private:
    void backtrack(const std::vector<int>& a, int start, std::vector<int>& path, std::vector<std::vector<int>>& out) {
        out.push_back(path);
        for (int i = start; i < std::ssize(a); ++i) {
            if (i > start && a[i] == a[i - 1]) continue;
            path.push_back(a[i]);
            backtrack(a, i + 1, path, out);
            path.pop_back();
        }
    }
};
""",
            trace=r"""
function run(nums) {
  const a = nums.slice().sort((x, y) => x - y), out = [], path = [];
  (function bt(start) {
    out.push('[' + path + ']');
    A.step(`Record [${path}].`, A.stack('path', path), A.arr('subsets', out, { hl: { [out.length - 1]: 'ok' } }));
    for (let i = start; i < a.length; i++) {
      if (i > start && a[i] === a[i - 1]) { A.step(`Skip a second ${a[i]} at this depth: it would repeat the branch we just explored.`, A.arr('sorted', a, { hl: { [i]: 'bad', [i - 1]: 'sel' } }), A.stack('path', path)); continue; }
      path.push(a[i]); bt(i + 1); path.pop();
    }
  })(0);
  A.step(`${out.length} distinct subsets.`, A.arr('subsets', out));
}
A.scenario('Duplicate 2s', 'nums = [1,2,2]', () => run([1, 2, 2]));
""",
        ),
    ],
)
