"""918. Maximum Sum Circular Subarray"""

PROBLEM = dict(
    num=918,
    slug='maximum-sum-circular-subarray',
    title='Maximum Sum Circular Subarray',
    diff='Medium',
    topic="Kadane's Algorithm",
    spec=r"""
`nums` is a **circular** array (the end connects to the start). Return the maximum possible sum of a non-empty subarray, where each
element may be used at most once.

**Example 1**
```
Input:  nums = [5,-3,5]
Output: 10   ([5,5], wrapping around)
```

**Example 2**
```
Input:  nums = [-3,-2,-3]
Output: -2
```

**Constraints**
* `1 <= n <= 3 * 10^4`; `-3 * 10^4 <= nums[i] <= 3 * 10^4`
""",
    test=r"""
static MaximumCircularSubarray solution;

TEST(finds) {
    expectEqual(3, solution.maxSubarraySumCircular({1, -2, 3, -2}));
    expectEqual(10, solution.maxSubarraySumCircular({5, -3, 5}));
    expectEqual(-2, solution.maxSubarraySumCircular({-3, -2, -3}));
    expectEqual(4, solution.maxSubarraySumCircular({3, -1, 2, -1}));
    expectEqual(-2, solution.maxSubarraySumCircular({-2}));
}
""",
    versions=[
        dict(
            name='All starts and lengths',
            idea='Begin at each number and go at most once around.',
            approach=r"""
**Brute force.** The remainder `% n` continues at the front. A part may contain every number at most once, so its length ends at `n`.

* Time: **O(n²)** — `n` starts with `n` lengths.
* Space: **O(1)**
""",
            code=r"""
class MaximumCircularSubarray {
public:
    int maxSubarraySumCircular(const std::vector<int>& nums) {
        int n = std::ssize(nums), best = nums[0];
        for (int start = 0; start < n; ++start) {
            int sum = 0;
            for (int length = 0; length < n; ++length) {
                sum += nums[(start + length) % n];
                best = std::max(best, sum);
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
  const n = a.length; let b = a[0]; A.step('The first number follows after the last one.', A.arr('nums', a)); for (let i = 0; i < n; i++) { let s = 0; for (let l = 0; l < n; l++) { s += a[(i + l) % n]; const m = s > b || (!i && !l); b = Math.max(b, s); A.step(`Start ${i}, length ${l + 1}: sum ${s}${m ? ', a new maximum' : ''}.`, A.arr('nums', a, { hl: { ...Object.fromEntries([...Array(l + 1).keys()].map(k => [(i + k) % n, m ? 'ok' : 'sel'])), [i]: 'cur' } }), A.vars({ best: b })); } } A.step(`Largest sum ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Around the end', '[5,-3,5]', () => run([5, -3, 5]));
A.scenario('Only negative numbers', '[-3,-2,-3]', () => run([-3, -2, -3]));
""",
        ),
        dict(
            name='Max and min Kadane',
            idea='A wrapping subarray is the total minus a minimum middle subarray; take the better of that and normal Kadane.',
            approach=r"""
**Two Kadanes in one pass.** The best subarray either does not wrap (normal Kadane maximum) or wraps, in which case it is
`total - (minimum subarray)`. If every number is negative, the minimum subarray is the whole array and the wrap formula would give an
empty subarray, so return the normal maximum.

* Time: **O(n)** — one pass.
* Space: **O(1)** — a few running sums.
""",
            code=r"""
class MaximumCircularSubarray {
public:
    int maxSubarraySumCircular(const std::vector<int>& nums) {
        int total = 0, curMax = 0, curMin = 0, best = nums[0], worst = nums[0];
        for (int x : nums) {
            curMax = std::max(x, curMax + x);
            best = std::max(best, curMax);
            curMin = std::min(x, curMin + x);
            worst = std::min(worst, curMin);
            total += x;
        }
        return best < 0 ? best : std::max(best, total - worst);
    }
};
""",
            trace=r"""
function run(a) {
  let total = 0, cmax = 0, cmin = 0, best = a[0], worst = a[0];
  A.step('Track the best subarray (normal Kadane) and the worst subarray at the same time. A wrapping answer equals total minus the worst middle part.', A.arr('nums', a), A.vars({ best, worst, total }));
  a.forEach((x, i) => {
    cmax = Math.max(x, cmax + x); best = Math.max(best, cmax);
    cmin = Math.min(x, cmin + x); worst = Math.min(worst, cmin);
    total += x;
    A.step(`Index ${i} (${x}): best ending here ${cmax}, worst ending here ${cmin}.`, A.arr('nums', a, { hl: { [i]: 'cur' } }), A.vars({ best, worst, total }));
  });
  const wrap = total - worst, res = best < 0 ? best : Math.max(best, wrap);
  A.step(best < 0 ? `Every number is negative, so the answer is the single largest value: ${best}.` : `Without wrapping: ${best}. With wrapping: ${total} − (${worst}) = ${wrap}. The answer is ${res}.`, A.text('Result', res, 'ok'));
}
A.scenario('Wrapping wins', 'nums = [5,-3,5]', () => run([5, -3, 5]));
A.scenario('No wrap', 'nums = [1,-2,3,-2]', () => run([1, -2, 3, -2]));
A.scenario('Edge: all negative', 'nums = [-3,-2,-3]', () => run([-3, -2, -3]));
""",
        ),
    ],
)
