"""540. Single Element in a Sorted Array"""

PROBLEM = dict(
    num=540,
    slug='single-element-in-a-sorted-array',
    title='Single Element in a Sorted Array',
    diff='Medium',
    topic='Binary Search',
    spec=r"""
In the sorted array `nums` every value appears exactly twice except one, which appears once. Find it in O(log n) time and O(1) space.

**Example**
```
[1,1,2,3,3,4,4,8,8]   → 2
[3,3,7,7,10,11,11]    → 10
```

**Constraints**
* `1 <= nums.length <= 10^5`
""",
    test=r"""
static SingleElementSorted solution;

TEST(examples) {
    expectEqual(2, solution.singleNonDuplicate({1, 1, 2, 3, 3, 4, 4, 8, 8}));
    expectEqual(10, solution.singleNonDuplicate({3, 3, 7, 7, 10, 11, 11}));
    expectEqual(5, solution.singleNonDuplicate({5}));
    expectEqual(1, solution.singleNonDuplicate({1, 2, 2, 3, 3}));
    expectEqual(9, solution.singleNonDuplicate({2, 2, 3, 3, 9}));
}
""",
    versions=[
        dict(
            name='XOR everything',
            idea='Equal numbers cancel under XOR, so only the single one remains.',
            approach=r"""
**Cancel the pairs.** `x ^ x = 0` and `x ^ 0 = x`. XOR of the whole array leaves the unpaired value. It ignores that the array is sorted.

* Time: **O(n)** — reads every number.
* Space: **O(1)**
""",
            code=r"""
class SingleElementSorted {
public:
    int singleNonDuplicate(const std::vector<int>& nums) {
        int x = 0;
        for (int v : nums) x ^= v;
        return x;
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(a) { let x = 0; A.step('XOR all numbers. Pairs cancel out.', A.arr('nums', a), A.vars({ x })); a.forEach((v, i) => { const o = x; x ^= v; A.step(`${o} XOR ${v} = ${x}.`, A.arr('nums', a, { hl: { [i]: 'cur' } }), A.vars({ x, binary: x.toString(2) })); }); A.step(`What is left is ${x}.`, A.text('Result', x, 'ok')); }
A.scenario('Example', '[3,3,7,7,10,11,11]', () => run([3, 3, 7, 7, 10, 11, 11]));
""",
        ),
        dict(
            name='Binary search on pairs',
            idea='Before the single element, pairs start at even indices; after it, at odd ones. Binary search for the switch.',
            approach=r"""
**Parity tells the side.** Take an even `mid`. If `nums[mid] == nums[mid + 1]`, all pairs up to here are intact and the single element is to the right.
Otherwise the pattern is already broken, so it is at `mid` or to the left.

* Time: **O(log n)** — half the range disappears each time.
* Space: **O(1)**
""",
            code=r"""
class SingleElementSorted {
public:
    int singleNonDuplicate(const std::vector<int>& nums) {
        int lo = 0, hi = std::ssize(nums) - 1;
        while (lo < hi) {
            int mid = std::midpoint(lo, hi);
            if (mid % 2 == 1) --mid;
            if (nums[mid] == nums[mid + 1]) lo = mid + 2;
            else hi = mid;
        }
        return nums[lo];
    }
};
""",
            trace=r"""
function run(a) {
  let lo = 0, hi = a.length - 1; A.step('Left of the single value, every pair starts at an even index.', A.arr('nums', a));
  while (lo < hi) { let m = (lo + hi) >> 1; if (m % 2) m--; const same = a[m] === a[m + 1]; A.step(`Indices ${m} and ${m + 1} hold ${a[m]} and ${a[m + 1]}: ${same ? 'a proper pair, so look right.' : 'the pattern is broken, so look left.'}`, A.arr('nums', a, { range: [lo, hi], hl: { [m]: 'cur', [m + 1]: same ? 'cur' : 'bad' } }), A.vars({ lo, hi })); if (same) lo = m + 2; else hi = m; }
  A.step(`Only index ${lo} is left: ${a[lo]}.`, A.arr('nums', a, { hl: { [lo]: 'ok' } }), A.text('Result', a[lo], 'ok'));
}
A.scenario('Near the front', '9 numbers', () => run([1, 1, 2, 3, 3, 4, 4, 8, 8]));
A.scenario('Near the back', '7 numbers', () => run([3, 3, 7, 7, 10, 11, 11]));
""",
        ),
    ],
)
