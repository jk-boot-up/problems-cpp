"""18. 4Sum"""

PROBLEM = dict(
    num=18,
    slug='4sum',
    title='4Sum',
    diff='Medium',
    topic='Two Pointers',
    spec=r"""
Return all unique quadruplets `[a, b, c, d]` from `nums` (distinct indices) whose sum equals `target`, in any order.

**Example**
```
nums = [1,0,-1,0,-2,2], target = 0 → [[-2,-1,1,2],[-2,0,0,2],[-1,0,0,1]]
nums = [2,2,2,2,2], target = 8      → [[2,2,2,2]]
```

**Constraints**
* `1 <= nums.length <= 200`; `-10^9 <= nums[i], target <= 10^9`
""",
    test=r"""
static FourSum solution;

TEST(examples) {
    expectEqual({{-2, -1, 1, 2}, {-2, 0, 0, 2}, {-1, 0, 0, 1}}, solution.fourSum({1, 0, -1, 0, -2, 2}, 0));
    expectEqual({{2, 2, 2, 2}}, solution.fourSum({2, 2, 2, 2, 2}, 8));
}

TEST(overflow) { expectEqual({}, solution.fourSum({1000000000, 1000000000, 1000000000, 1000000000}, -294967296)); }
""",
    versions=[
        dict(
            name='Four loops and a set',
            idea='Test all groups of four numbers and remove duplicates.',
            approach=r"""
**Brute force.** After sorting, equal groups look the same, so a set recognizes them. The sums need `long long`, since four large numbers exceed the range of `int`.

* Time: **O(n⁴)** — all groups of four.
* Space: **O(n + r)** — sorted copy and `r` different results in the set.
""",
            code=r"""
class FourSum {
public:
    std::vector<std::vector<int>> fourSum(const std::vector<int>& nums, int target) {
        std::vector<int> a = nums;
        std::sort(a.begin(), a.end());
        int n = std::ssize(a);
        MyHashSet<std::vector<int>> seen;
        std::vector<std::vector<int>> out;
        for (int i = 0; i < n; ++i)
            for (int j = i + 1; j < n; ++j)
                for (int k = j + 1; k < n; ++k)
                    for (int l = k + 1; l < n; ++l) {
                        if (static_cast<long long>(a[i]) + a[j] + a[k] + a[l] != target) continue;
                        std::vector<int> four = {a[i], a[j], a[k], a[l]};
                        if (seen.insert(four)) out.push_back(four);
                    }
        return out;
    }
};
""",
            tc='exp',
            sc='n',
            trace=r"""
function run(a, t) {
  a = a.slice().sort((x, y) => x - y); const n = a.length, O = []; A.step(`Sort, then test all groups of four for the sum ${t}.`, A.arr('nums', a)); for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) for (let k = j + 1; k < n; k++) for (let l = k + 1; l < n; l++) { const q = [a[i], a[j], a[k], a[l]], s = q.reduce((x, y) => x + y), o = s === t, d = o && O.includes(q.join(' ')); if (o && !d) O.push(q.join(' ')); A.step(`${q.join(', ')}: sum ${s}${d ? ', already known' : o ? ', a new result' : ''}.`, A.arr('nums', a, { hl: Object.fromEntries([i, j, k, l].map(x => [x, d ? 'alt' : o ? 'ok' : 'bad'])) }), A.arr('found', O, { noIdx: true })); } A.step(`${O.length} result${O.length === 1 ? '' : 's'}.`, A.arr('Result', O, { noIdx: true }));
}
A.scenario('Three results', '[1,0,-1,0,-2,2], sum 0', () => run([1, 0, -1, 0, -2, 2], 0));
A.scenario('Only equal numbers', '[2,2,2,2,2], sum 8', () => run([2, 2, 2, 2, 2], 8));
""",
        ),
        dict(
            name='Sort + two loops + two pointers',
            idea='Fix two numbers with nested loops (skipping duplicates), then find the remaining pair with two pointers.',
            approach=r"""
**Extend 3Sum.** Sort. Loop `i`, then `j > i` (skipping equal neighbours), then two pointers on the rest. Sums use `long long`, since four
values near 10⁹ overflow an `int`.

* Time: **O(n³)** — n² pairs × a linear scan.
* Space: **O(log n)** — sorting (plus the output).
""",
            code=r"""
class FourSum {
public:
    std::vector<std::vector<int>> fourSum(const std::vector<int>& nums, int target) {
        std::vector<int> a = nums;
        std::sort(a.begin(), a.end());
        std::vector<std::vector<int>> out;
        int n = std::ssize(a);
        for (int i = 0; i < n - 3; ++i) {
            if (i > 0 && a[i] == a[i - 1]) continue;
            for (int j = i + 1; j < n - 2; ++j) {
                if (j > i + 1 && a[j] == a[j - 1]) continue;
                int l = j + 1, r = n - 1;
                while (l < r) {
                    long long sum = static_cast<long long>(a[i]) + a[j] + a[l] + a[r];
                    if (sum < target) ++l;
                    else if (sum > target) --r;
                    else {
                        out.push_back({a[i], a[j], a[l], a[r]});
                        while (l < r && a[l] == a[l + 1]) ++l;
                        while (l < r && a[r] == a[r - 1]) --r;
                        ++l;
                        --r;
                    }
                }
            }
        }
        return out;
    }
};
""",
            trace=r"""
function run(nums, t) {
  const a = nums.slice().sort((x, y) => x - y), n = a.length, out = [];
  A.step('Sort. Fix the first two numbers with two loops; find the last two with two pointers.', A.arr('sorted', a), A.vars({ target: t }));
  for (let i = 0; i < n - 3; i++) { if (i && a[i] === a[i - 1]) continue; for (let j = i + 1; j < n - 2; j++) { if (j > i + 1 && a[j] === a[j - 1]) continue;
    let l = j + 1, r = n - 1;
    while (l < r) { const s = a[i] + a[j] + a[l] + a[r]; if (s === t) { out.push(`[${a[i]},${a[j]},${a[l]},${a[r]}]`); A.step(`${a[i]} + ${a[j]} + ${a[l]} + ${a[r]} = ${t}. Record it.`, A.arr('sorted', a, { ptr: [[i, 'i'], [j, 'j'], [l, 'l'], [r, 'r']], hl: { [i]: 'ok', [j]: 'ok', [l]: 'ok', [r]: 'ok' } }), A.arr('quadruplets', out)); while (l < r && a[l] === a[l + 1]) l++; while (l < r && a[r] === a[r - 1]) r--; l++; r--; } else if (s < t) l++; else r--; }
  } }
  A.step(`${out.length} unique quadruplets.`, A.arr('quadruplets', out));
}
A.scenario('Classic', 'nums = [1,0,-1,0,-2,2], target = 0', () => run([1, 0, -1, 0, -2, 2], 0));
""",
        ),
    ],
)
