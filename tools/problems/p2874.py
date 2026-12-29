"""2874. Maximum Value of an Ordered Triplet II"""

PROBLEM = dict(
    num=2874,
    slug='maximum-value-of-an-ordered-triplet-ii',
    title='Maximum Value of an Ordered Triplet II',
    diff='Medium',
    topic='Array',
    spec=r"""
Return the largest value of `(nums[i] - nums[j]) * nums[k]` for `i < j < k`, or 0 if all are negative.

**Example**
```
[12,6,1,2,7]   → 77
[1,10,3,4,19]  → 133
[1,2,3]        → 0
```

**Constraints**
* `3 <= nums.length <= 10^5`, `1 <= nums[i] <= 10^6`
""",
    test=r"""
static OrderedTripletValue solution;

TEST(examples) {
    expectEqual(77LL, solution.maximumTripletValue({12, 6, 1, 2, 7}));
    expectEqual(133LL, solution.maximumTripletValue({1, 10, 3, 4, 19}));
    expectEqual(0LL, solution.maximumTripletValue({1, 2, 3}));
    expectEqual(999999000000LL, solution.maximumTripletValue({1000000, 1, 1000000}));
}
""",
    versions=[
        dict(
            name='Maxima on both sides',
            idea='For each middle element, take the largest one before and the largest one after it.',
            approach=r"""
**Fix the middle.** Precompute the largest element to the right of each index, and keep the largest one on the left while going through the array.

* Time: **O(n)** — two passes.
* Space: **O(n)** — the maxima on the right.
""",
            code=r"""
class OrderedTripletValue {
public:
    long long maximumTripletValue(const std::vector<int>& nums) {
        int n = std::ssize(nums);
        std::vector<int> after(n + 1);
        for (int i = n - 1; i >= 0; --i) after[i] = std::max(after[i + 1], nums[i]);
        long long best = 0;
        int before = nums[0];
        for (int j = 1; j < n - 1; ++j) {
            best = std::max(best, static_cast<long long>(before - nums[j]) * after[j + 1]);
            before = std::max(before, nums[j]);
        }
        return best;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(a) {
  const n = a.length, R = []; for (let i = n - 1; i >= 0; i--) R[i] = Math.max(R[i + 1] || 0, a[i]); A.step('Largest element from each index on.', A.arr('nums', a), A.arr('from here on', R)); let b = 0, m = a[0]; for (let j = 1; j < n - 1; j++) { const v = (m - a[j]) * R[j + 1]; b = Math.max(b, v); A.step(`Middle ${a[j]}: (${m} − ${a[j]}) × ${R[j + 1]} = ${v}.`, A.arr('nums', a, { hl: { [a.indexOf(m)]: 'alt', [j]: 'cur', [a.lastIndexOf(R[j + 1])]: 'ok' } }), A.arr('from here on', R, { hl: { [j + 1]: 'ok' } }), A.vars({ best: b })); m = Math.max(m, a[j]); } A.step(`Largest value: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Large first element', '[12,6,1,2,7]', () => run([12, 6, 1, 2, 7]));
""",
        ),
        dict(
            name='Three running maxima',
            idea='Treat each element as k, then as j, then as i, using the best values before it.',
            approach=r"""
**Update in reverse order.** Keep the largest element and the largest difference `nums[i] - nums[j]` so far. For each `x`: as the third element, it gives `difference · x`; as the second one, it may improve the difference; as the first one, the maximum. This order ensures that the indices are different.

* Time: **O(n)** — one pass.
* Space: **O(1)**
""",
            code=r"""
class OrderedTripletValue {
public:
    long long maximumTripletValue(const std::vector<int>& nums) {
        long long best = 0;
        int max = 0, difference = 0;
        for (int x : nums) {
            best = std::max(best, static_cast<long long>(difference) * x);
            difference = std::max(difference, max - x);
            max = std::max(max, x);
        }
        return best;
    }
};
""",
            trace=r"""
function run(a) {
  let b = 0, m = 0, d = 0; A.step('Keep the largest element and the largest difference so far.', A.arr('nums', a)); a.forEach((x, i) => { const v = d * x, t = `As third: ${d} × ${x} = ${v}. As second: ${m} − ${x} = ${m - x}.`; b = Math.max(b, v); d = Math.max(d, m - x); m = Math.max(m, x); A.step(i ? t : `${x} is the first element.`, A.arr('nums', a, { hl: { [i]: 'cur' } }), A.vars({ 'largest element': m, 'largest difference': d, best: b })); }); A.step(`Largest value: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Large first element', '[12,6,1,2,7]', () => run([12, 6, 1, 2, 7]));
A.scenario('Large last element', '[1,10,3,4,19]', () => run([1, 10, 3, 4, 19]));
""",
        ),
    ],
)
