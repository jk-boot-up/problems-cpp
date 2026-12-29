"""1749. Maximum Absolute Sum of Any Subarray"""

PROBLEM = dict(
    num=1749,
    slug='maximum-absolute-sum-of-any-subarray',
    title='Maximum Absolute Sum of Any Subarray',
    diff='Medium',
    topic='Prefix Sum',
    spec=r"""
Return the largest absolute value of the sum of any (possibly empty) subarray.

**Example**
```
[1,-3,2,3,-4]    → 5   ([2,3])
[2,-5,1,-4,3,-2] → 8   ([-5,1,-4])
```

**Constraints**
* `1 <= nums.length <= 10^5`
""",
    test=r"""
static MaximumAbsoluteSum solution;

TEST(examples) {
    expectEqual(5, solution.maxAbsoluteSum({1, -3, 2, 3, -4}));
    expectEqual(8, solution.maxAbsoluteSum({2, -5, 1, -4, 3, -2}));
    expectEqual(0, solution.maxAbsoluteSum({0}));
    expectEqual(3, solution.maxAbsoluteSum({-1, -2}));
}
""",
    versions=[
        dict(
            name='Extend from each start',
            idea='Compute the sums of all subarrays.',
            approach=r"""
**Brute force.** The sum grows with each step to the right, so no inner summation is needed.

* Time: **O(n²)** — all pairs of borders.
* Space: **O(1)**
""",
            code=r"""
class MaximumAbsoluteSum {
public:
    int maxAbsoluteSum(const std::vector<int>& nums) {
        int best = 0;
        for (int i = 0; i < std::ssize(nums); ++i) {
            int sum = 0;
            for (int j = i; j < std::ssize(nums); ++j) {
                sum += nums[j];
                best = std::max(best, std::abs(sum));
            }
        }
        return best;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(a) {
  let b = 0; A.step('Extend from every start.', A.arr('nums', a)); a.forEach((_, i) => { let s = 0; const S = a.map((x, j) => (j < i ? '' : (s += x))); const m = Math.max(...S.filter(x => x !== '').map(Math.abs)); b = Math.max(b, m); A.step(`From index ${i}: the largest absolute sum is ${m}.`, A.arr('nums', a, { hl: { [i]: 'cur' } }), A.arr('sum up to here', S, { hl: { [S.findIndex(x => x !== '' && Math.abs(x) === m)]: 'ok' } }), A.vars({ best: b })); }); A.step(`Largest absolute sum: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Positive sum wins', '[1,-3,2,3,-4]', () => run([1, -3, 2, 3, -4]));
""",
        ),
        dict(
            name='Kadane in both directions',
            idea='Follow the largest and the smallest sum that end at each position.',
            approach=r"""
**Two running sums.** `high` is the largest sum of a subarray that ends here, or 0; `low` is the smallest one, or 0. The answer is the largest of all `high` and `-low`.

* Time: **O(n)** — one pass.
* Space: **O(1)**
""",
            code=r"""
class MaximumAbsoluteSum {
public:
    int maxAbsoluteSum(const std::vector<int>& nums) {
        int high = 0, low = 0, best = 0;
        for (int x : nums) {
            high = std::max(0, high + x);
            low = std::min(0, low + x);
            best = std::max(best, std::max(high, -low));
        }
        return best;
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(a) {
  let h = 0, l = 0, b = 0; A.step('Two running sums.', A.arr('nums', a), A.vars({ high: 0, low: 0 })); a.forEach((x, i) => { const p = h + x, q = l + x; h = Math.max(0, p); l = Math.min(0, q); b = Math.max(b, h, -l); A.step(`Add ${x}: ${p < 0 ? 'the high sum restarts at 0' : q > 0 ? 'the low sum restarts at 0' : 'both sums continue'}.`, A.arr('nums', a, { hl: { [i]: 'cur' } }), A.vars({ high: h, low: l, best: b })); }); A.step(`Largest absolute sum: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Negative sum wins', '[2,-5,1,-4,3,-2]', () => run([2, -5, 1, -4, 3, -2]));
""",
        ),
        dict(
            name='Highest minus lowest prefix',
            idea='Every subarray sum is the difference of two prefix sums, and the absolute value ignores their order.',
            approach=r"""
**Extremes.** The largest difference between two prefix sums is maximum minus minimum. Whichever comes first only decides the sign. The empty prefix 0 counts too.

* Time: **O(n)** — one pass.
* Space: **O(1)**
""",
            code=r"""
class MaximumAbsoluteSum {
public:
    int maxAbsoluteSum(const std::vector<int>& nums) {
        int prefix = 0, min = 0, max = 0;
        for (int x : nums) {
            prefix += x;
            min = std::min(min, prefix);
            max = std::max(max, prefix);
        }
        return max - min;
    }
};
""",
            trace=r"""
function run(a) {
  const P = [0]; A.step('Start with the empty prefix.', A.arr('nums', a), A.arr('prefix sum', P)); a.forEach((x, i) => { P.push(P.at(-1) + x); const m = Math.min(...P), M = Math.max(...P); A.step(`Add ${x}: ${P.at(-1)}.`, A.arr('nums', a, { hl: { [i]: 'cur' } }), A.arr('prefix sum', P, { hl: { [P.indexOf(M)]: 'ok', [P.indexOf(m)]: 'alt' } }), A.vars({ lowest: m, highest: M })); }); const m = Math.min(...P), M = Math.max(...P), i = Math.min(P.indexOf(m), P.indexOf(M)), j = Math.max(P.indexOf(m), P.indexOf(M)); A.step(`${M} − ${m < 0 ? `(${m})` : m} = ${M - m}.`, A.arr('nums', a, { hl: Object.fromEntries([...Array(j - i).keys()].map(k => [i + k, 'ok'])) }), A.text('Result', M - m, 'ok'));
}
A.scenario('Positive sum wins', '[1,-3,2,3,-4]', () => run([1, -3, 2, 3, -4]));
A.scenario('Negative sum wins', '[2,-5,1,-4,3,-2]', () => run([2, -5, 1, -4, 3, -2]));
""",
        ),
    ],
)
