"""152. Maximum Product Subarray"""

PROBLEM = dict(
    num=152,
    slug='maximum-product-subarray',
    title='Maximum Product Subarray',
    diff='Medium',
    topic='1D DP',
    spec=r"""
Return the largest product of a contiguous non-empty subarray of `nums` (it fits in 32 bits).

**Example**
```
[2,3,-2,4] → 6,   [-2,0,-1] → 0,   [-2,3,-4] → 24
```

**Constraints**
* `1 <= nums.length <= 2 * 10^4`; `-10 <= nums[i] <= 10`
""",
    test=r"""
static MaximumProductSubarray solution;

TEST(examples) {
    expectEqual(6, solution.maxProduct({2, 3, -2, 4}));
    expectEqual(0, solution.maxProduct({-2, 0, -1}));
    expectEqual(24, solution.maxProduct({-2, 3, -4}));
}

TEST(single) { expectEqual(-3, solution.maxProduct({-3})); }
""",
    versions=[
        dict(
            name='All subarrays',
            idea='Extend each start and keep the running product.',
            approach=r"""
**Brute force.** One more number needs only one multiplication. Do not stop at negative products, because another negative number may turn the sign again.

* Time: **O(n²)** — all pairs of start and end.
* Space: **O(1)**
""",
            code=r"""
class MaximumProductSubarray {
public:
    int maxProduct(const std::vector<int>& nums) {
        int best = nums[0];
        for (int start = 0; start < std::ssize(nums); ++start) {
            int product = 1;
            for (int end = start; end < std::ssize(nums); ++end) {
                product *= nums[end];
                best = std::max(best, product);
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
  let b = a[0]; A.step('Extend from every start.', A.arr('nums', a), A.vars({ best: b })); for (let i = 0; i < a.length; i++) { let p = 1; for (let j = i; j < a.length; j++) { p *= a[j]; p = p || 0; const n = p > b; b = Math.max(b, p); A.step(`${i} to ${j}: product ${p}${n ? ', a new maximum' : ''}.`, A.arr('nums', a, { range: [i, j], hl: { [j]: n ? 'ok' : 'cur' } }), A.vars({ product: p, best: b })); } } A.step(`Largest product ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Two negatives', '[-2,3,-4]', () => run([-2, 3, -4]));
A.scenario('One negative', '[2,3,-2,4]', () => run([2, 3, -2, 4]));
""",
        ),
        dict(
            name='Max and min running products',
            idea='Track both the largest and smallest product ending here: a negative number swaps their roles.',
            approach=r"""
**Kadane with two values.** `hi` and `lo` are the largest and smallest products of a subarray ending at `i`. For a negative `x`, swap
them first. Then `hi = max(x, hi·x)`, `lo = min(x, lo·x)`, and track the best `hi`.

* Time: **O(n)** — one pass.
* Space: **O(1)** — three numbers.
""",
            code=r"""
class MaximumProductSubarray {
public:
    int maxProduct(const std::vector<int>& nums) {
        int hi = nums[0], lo = nums[0], best = nums[0];
        for (int i = 1; i < std::ssize(nums); ++i) {
            int x = nums[i];
            if (x < 0) {
                int t = hi;
                hi = lo;
                lo = t;
            }
            hi = std::max(x, hi * x);
            lo = std::min(x, lo * x);
            best = std::max(best, hi);
        }
        return best;
    }
};
""",
            trace=r"""
function run(a) {
  let hi = a[0], lo = a[0], best = a[0];
  A.step('hi and lo are the largest and smallest products of a subarray ending at the current index. A negative number turns the smallest into the largest.', A.arr('nums', a, { hl: { 0: 'cur' } }), A.vars({ hi, lo, best }));
  for (let i = 1; i < a.length; i++) {
    const x = a[i]; let swapped = false;
    if (x < 0) { [hi, lo] = [lo, hi]; swapped = true; }
    hi = Math.max(x, hi * x); lo = Math.min(x, lo * x); best = Math.max(best, hi);
    A.step(`${x}${swapped ? ' is negative, so hi and lo swap first' : ''}: hi = ${hi}, lo = ${lo}. Best: ${best}.`, A.arr('nums', a, { hl: { [i]: 'cur' } }), A.vars({ hi, lo, best }));
  }
  A.step(`The maximum product is ${best}.`, A.text('Result', best, 'ok'));
}
A.scenario('Two negatives', 'nums = [-2,3,-4]', () => run([-2, 3, -4]));
A.scenario('Classic', 'nums = [2,3,-2,4]', () => run([2, 3, -2, 4]));
""",
        ),
    ],
)
