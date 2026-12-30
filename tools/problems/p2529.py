"""2529. Maximum Count of Positive Integer and Negative Integer"""

PROBLEM = dict(
    num=2529,
    slug='maximum-count-of-positive-integer-and-negative-integer',
    title='Maximum Count of Positive Integer and Negative Integer',
    diff='Easy',
    topic='Binary Search',
    spec=r"""
`nums` is sorted in ascending order. Return the larger of the number of positive and the number of negative integers (0 is neither).

**Example**
```
[-2,-1,-1,1,2,3]   → 3
[-3,-2,-1,0,0,1,2] → 3
[5,20,66,1314]     → 4
```

**Constraints**
* `1 <= nums.length <= 2000`
""",
    test=r"""
static PositiveNegativeCount solution;

TEST(examples) {
    expectEqual(3, solution.maximumCount({-2, -1, -1, 1, 2, 3}));
    expectEqual(3, solution.maximumCount({-3, -2, -1, 0, 0, 1, 2}));
    expectEqual(4, solution.maximumCount({5, 20, 66, 1314}));
    expectEqual(0, solution.maximumCount({0, 0}));
}
""",
    versions=[
        dict(
            name='Count in one pass',
            idea='Look at the sign of each number.',
            approach=r"""
**Simple loop.** Works for unsorted arrays as well.

* Time: **O(n)** — one pass.
* Space: **O(1)**
""",
            code=r"""
class PositiveNegativeCount {
public:
    int maximumCount(const std::vector<int>& nums) {
        int positive = 0, negative = 0;
        for (int x : nums) {
            if (x > 0) ++positive;
            if (x < 0) ++negative;
        }
        return std::max(positive, negative);
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(a) {
  let p = 0, n = 0; A.step('Count both signs.', A.arr('nums', a)); a.forEach((x, i) => { if (x > 0) p++; if (x < 0) n++; A.step(`${x} is ${x > 0 ? 'positive' : x < 0 ? 'negative' : 'neither'}.`, A.arr('nums', a, { hl: { [i]: x > 0 ? 'ok' : x < 0 ? 'alt' : 'bad' } }), A.vars({ positive: p, negative: n })); }); A.step(`Larger count: ${Math.max(p, n)}.`, A.text('Result', Math.max(p, n), 'ok'));
}
A.scenario('Zeros in the middle', '7 numbers', () => run([-3, -2, -1, 0, 0, 1, 2]));
""",
        ),
        dict(
            name='Two borders by binary search',
            idea='The first number that is not negative and the first positive one give both counts.',
            approach=r"""
**Lower bound.** The index of the first element `>= 0` is the number of negative ones. The number of positive ones is `n` minus the index of the first element `>= 1`.

* Time: **O(log n)** — two binary searches.
* Space: **O(1)**
""",
            code=r"""
class PositiveNegativeCount {
public:
    int maximumCount(const std::vector<int>& nums) {
        return std::max(firstAtLeast(nums, 0), static_cast<int>(nums.size()) - firstAtLeast(nums, 1));
    }

private:
    int firstAtLeast(const std::vector<int>& nums, int target) {
        int lo = 0, hi = std::ssize(nums);
        while (lo < hi) {
            int mid = std::midpoint(lo, hi);
            if (nums[mid] >= target) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }
};
""",
            trace=r"""
function run(a) {
  A.step('The array is sorted: find two borders.', A.arr('nums', a)); const f = t => { let l = 0, h = a.length; while (l < h) { const m = (l + h) >> 1, o = a[m] >= t; A.step(`First element ≥ ${t}: ${a[m]} is ${o ? 'large enough, go left' : 'too small, go right'}.`, A.arr('nums', a, { range: [l, h - 1], hl: { [m]: o ? 'ok' : 'bad' } })); if (o) h = m; else l = m + 1; } return l; }; const p = f(0), q = f(1); A.step(`${p} negative, ${a.length} − ${q} = ${a.length - q} positive.`, A.arr('nums', a, { hl: Object.fromEntries(a.map((_, i) => [i, i < p ? 'alt' : i >= q ? 'ok' : ''])) })); A.step(`Larger count: ${Math.max(p, a.length - q)}.`, A.text('Result', Math.max(p, a.length - q), 'ok'));
}
A.scenario('Zeros in the middle', '7 numbers', () => run([-3, -2, -1, 0, 0, 1, 2]));
A.scenario('Only positive numbers', '4 numbers', () => run([5, 20, 66, 1314]));
""",
        ),
    ],
)
