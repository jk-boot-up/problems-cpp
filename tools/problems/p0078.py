"""78. Subsets"""

PROBLEM = dict(
    num=78,
    slug='subsets',
    title='Subsets',
    diff='Medium',
    topic='Backtracking',
    spec=r"""
Given an array of **unique** integers, return all possible subsets (the power set), in any order, without duplicates.

**Example**
```
[1,2,3] → [[],[1],[2],[1,2],[3],[1,3],[2,3],[1,2,3]]
```

**Constraints**
* `1 <= nums.length <= 10`
""",
    test=r"""
static Subsets solution;

TEST(three) {
    auto got = asSet(solution.subsets({1, 2, 3}));
    expectEqual(8, std::ssize(got));
    for (const std::vector<int>& subset : std::vector<std::vector<int>>{{}, {1, 2, 3}, {2}, {1, 3}}) {
        expectTrue(got.contains(subset));
    }
}

TEST(single) { expectEqual({{}, {0}}, solution.subsets({0})); }
""",
    versions=[
        dict(
            name='Bitmask enumeration',
            idea='Each number from 0 to 2ⁿ − 1 is a bitmask choosing a subset.',
            approach=r"""
**Bitmasks.** For `mask` in `0 .. 2ⁿ - 1`, include `nums[i]` when bit `i` is set.

* Time: **O(n · 2ⁿ)** — 2ⁿ masks, n bits each.
* Space: **O(n)** — one subset at a time (plus the output).
""",
            code=r"""
class Subsets {
public:
    std::vector<std::vector<int>> subsets(const std::vector<int>& nums) {
        std::vector<std::vector<int>> out;
        for (int mask = 0; mask < (1 << static_cast<int>(nums.size())); ++mask) {
            std::vector<int> s;
            for (int i = 0; i < std::ssize(nums); ++i) {
                if (((mask >> i) & 1) == 1) s.push_back(nums[i]);
            }
            out.push_back(std::move(s));
        }
        return out;
    }
};
""",
            tc='exp',
            sc='n',
            trace=r"""
function run(nums) {
  const out = [];
  for (let m = 0; m < 1 << nums.length; m++) {
    const s = nums.filter((_, i) => (m >> i) & 1); out.push('[' + s + ']');
    A.step(`Mask ${m.toString(2).padStart(nums.length, '0')} picks [${s}].`, A.arr('nums', nums, { hl: Object.fromEntries(nums.map((_, i) => [i, (m >> i) & 1 ? 'ok' : 'dim'])) }), A.arr('subsets', out));
  }
}
A.scenario('Three numbers', 'nums = [1,2,3]', () => run([1, 2, 3]));
""",
        ),
        dict(
            name='Backtracking',
            idea='Each element is either in or out; backtracking records the path at every node of the decision tree.',
            approach=r"""
**Start index recursion.** Record the current path, then for each `i >= start` add `nums[i]`, recurse with `i + 1`, remove it.
Every subset is produced exactly once, in increasing index order.

* Time: **O(n · 2ⁿ)** — 2ⁿ subsets, each copied in O(n).
* Space: **O(n)** — the recursion depth.
""",
            code=r"""
class Subsets {
public:
    std::vector<std::vector<int>> subsets(const std::vector<int>& nums) {
        std::vector<std::vector<int>> out;
        std::vector<int> path;
        backtrack(nums, 0, path, out);
        return out;
    }

private:
    void backtrack(const std::vector<int>& nums, int start, std::vector<int>& path,
                   std::vector<std::vector<int>>& out) {
        out.push_back(path);
        for (int i = start; i < std::ssize(nums); ++i) {
            path.push_back(nums[i]);
            backtrack(nums, i + 1, path, out);
            path.pop_back();
        }
    }
};
""",
            trace=r"""
function run(nums) {
  const out = [], path = [];
  (function bt(start) {
    out.push('[' + path + ']');
    A.step(`Record [${path}].`, A.arr('nums', nums, { hl: Object.fromEntries(path.map(v => [nums.indexOf(v), 'sel'])) }), A.stack('path', path), A.arr('subsets', out, { hl: { [out.length - 1]: 'ok' } }));
    for (let i = start; i < nums.length; i++) { path.push(nums[i]); bt(i + 1); path.pop(); }
  })(0);
  A.step(`${out.length} subsets = 2^${nums.length}.`, A.arr('subsets', out));
}
A.scenario('Three numbers', 'nums = [1,2,3]', () => run([1, 2, 3]));
""",
        ),
    ],
)
