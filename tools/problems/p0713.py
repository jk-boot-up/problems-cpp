"""713. Subarray Product Less Than K"""

PROBLEM = dict(
    num=713,
    slug='subarray-product-less-than-k',
    title='Subarray Product Less Than K',
    diff='Medium',
    topic='Sliding Window',
    spec=r"""
Given positive integers `nums`, return the number of contiguous subarrays whose product is **strictly less** than `k`.

**Example**
```
nums = [10,5,2,6], k = 100 → 8,   nums = [1,2,3], k = 0 → 0
```

**Constraints**
* `1 <= nums.length <= 3 * 10^4`; `1 <= nums[i] <= 1000`; `0 <= k <= 10^6`
""",
    test=r"""
static SubarrayProductLessThanK solution;

TEST(examples) {
    expectEqual(8, solution.numSubarrayProductLessThanK({10, 5, 2, 6}, 100));
    expectEqual(0, solution.numSubarrayProductLessThanK({1, 2, 3}, 0));
    expectEqual(0, solution.numSubarrayProductLessThanK({1, 1, 1}, 1));
}
""",
    versions=[
        dict(
            name='Extend from each start',
            idea='Multiply from every start as long as the product is small enough.',
            approach=r"""
**Brute force.** All numbers are at least 1, so the product never gets smaller; stop at the first product that is too large.

* Time: **O(n²)** — up to `n` steps per start.
* Space: **O(1)**
""",
            code=r"""
class SubarrayProductLessThanK {
public:
    int numSubarrayProductLessThanK(const std::vector<int>& nums, int k) {
        int count = 0;
        for (int start = 0; start < std::ssize(nums); ++start) {
            long long product = 1;
            for (int end = start; end < std::ssize(nums); ++end) {
                product *= nums[end];
                if (product >= k) break;
                ++count;
            }
        }
        return count;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(a, k) {
  let c = 0; A.step(`Products below ${k}.`, A.arr('nums', a)); for (let i = 0; i < a.length; i++) { let p = 1; for (let j = i; j < a.length; j++) { p *= a[j]; const o = p < k; if (o) c++; A.step(`${a.slice(i, j + 1).join(' · ')} = ${p}${o ? '' : ': too large, stop'}.`, A.arr('nums', a, { range: [i, j], hl: { [j]: o ? 'ok' : 'bad' } }), A.vars({ count: c })); if (!o) break; } } A.step(`${c} subarrays.`, A.text('Result', c, 'ok'));
}
A.scenario('Limit 100', '[10,5,2,6]', () => run([10, 5, 2, 6], 100));
A.scenario('Many ones', '[1,1,3,1], k = 3', () => run([1, 1, 3, 1], 3));
""",
        ),
        dict(
            name='Sliding window on the product',
            idea='Grow the window right, shrink left while the product is too big; every window ending at right contributes its length.',
            approach=r"""
**Window.** Multiply in `nums[right]`; while the product is `>= k`, divide out `nums[left]` and advance. All subarrays ending at `right` and
starting in `[left, right]` are valid: add `right - left + 1`. If `k <= 1`, nothing qualifies.

* Time: **O(n)** — each index enters and leaves once.
* Space: **O(1)** — a product and two indices.
""",
            code=r"""
class SubarrayProductLessThanK {
public:
    int numSubarrayProductLessThanK(const std::vector<int>& nums, int k) {
        if (k <= 1) return 0;
        long long product = 1;
        int count = 0, left = 0;
        for (int right = 0; right < std::ssize(nums); ++right) {
            product *= nums[right];
            while (product >= k) product /= nums[left++];
            count += right - left + 1;
        }
        return count;
    }
};
""",
            trace=r"""
function run(a, k) {
  let prod = 1, left = 0, count = 0;
  for (let r = 0; r < a.length; r++) {
    prod *= a[r]; let shrunk = 0;
    while (prod >= k) { prod /= a[left++]; shrunk++; }
    count += r - left + 1;
    A.step(`Multiply in ${a[r]}.${shrunk ? ` The product reached ${k}, so drop ${shrunk} from the left.` : ''} Product ${prod}. ${r - left + 1} subarray${r - left ? 's' : ''} end here. Total ${count}.`, A.arr('nums', a, { range: [left, r], hl: { [r]: 'cur' } }), A.vars({ product: prod, count }));
  }
  A.step(`${count} subarrays have a product below ${k}.`, A.text('Result', count, 'ok'));
}
A.scenario('k = 100', 'nums = [10,5,2,6]', () => run([10, 5, 2, 6], 100));
""",
        ),
    ],
)
