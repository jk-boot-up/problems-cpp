"""53. Maximum Subarray"""

PROBLEM = dict(
    num=53,
    slug='maximum-subarray',
    title='Maximum Subarray',
    diff='Medium',
    topic="Kadane's Algorithm",
    spec=r"""
Given an integer array `nums`, find the contiguous subarray (at least one element) with the largest sum, and return that sum.

**Example 1**
```
Input:  nums = [-2,1,-3,4,-1,2,1,-5,4]
Output: 6   ([4,-1,2,1])
```

**Example 2**
```
Input:  nums = [-1]
Output: -1
```

**Constraints**
* `1 <= nums.length <= 10^5`; `-10^4 <= nums[i] <= 10^4`
""",
    test=r"""
static MaximumSubarray solution;

TEST(classic) { expectEqual(6, solution.maxSubArray({-2, 1, -3, 4, -1, 2, 1, -5, 4})); }

TEST(allNegative) { expectEqual(-1, solution.maxSubArray({-3, -1, -2})); }

TEST(wholeArray) { expectEqual(23, solution.maxSubArray({5, 4, -1, 7, 8})); }
""",
    versions=[
        dict(
            name='Brute force over all starts',
            idea='For each start, extend to every end, keeping a running sum.',
            approach=r"""
**All subarrays.** For each start `i`, accumulate `sum` while extending `j` and keep the maximum.

* Time: **O(n²)** — about n²/2 subarrays.
* Space: **O(1)** — a running sum.
""",
            code=r"""
class MaximumSubarray {
public:
    int maxSubArray(const std::vector<int>& nums) {
        int best = INT_MIN;
        for (int i = 0; i < std::ssize(nums); ++i) {
            int sum = 0;
            for (int j = i; j < std::ssize(nums); ++j) {
                sum += nums[j];
                best = std::max(best, sum);
            }
        }
        return best;
    }
};
""",
            trace=r"""
function run(a) {
  let best = -Infinity, checks = 0;
  for (let i = 0; i < a.length; i++) {
    let sum = 0, bj = i, bsum = -Infinity;
    for (let j = i; j < a.length; j++) { sum += a[j]; checks++; if (sum > bsum) { bsum = sum; bj = j; } }
    if (bsum > best) best = bsum;
    A.step(`Start ${i}: the best end is ${bj}, with sum ${bsum}. Overall best: ${best}.`, A.arr('nums', a, { range: [i, bj], hl: { [i]: 'cur' } }), A.vars({ best, subarraysChecked: checks }));
  }
  A.step(`${checks} subarrays checked. The answer is ${best}.`, A.text('Result', best, 'ok'));
}
A.scenario('Classic', 'nums = [-2,1,-3,4,-1,2,1,-5,4]', () => run([-2, 1, -3, 4, -1, 2, 1, -5, 4]));
""",
        ),
        dict(
            name="Kadane's algorithm",
            idea='Kadane: the best subarray ending here either extends the previous one or starts fresh at this element.',
            approach=r"""
**Kadane's algorithm.** `cur` = best sum of a subarray ending at `i` = `max(nums[i], cur + nums[i])`: extending only helps if `cur`
is positive. Track the maximum `cur` ever seen.

* Time: **O(n)** — one pass.
* Space: **O(1)** — two numbers.
""",
            code=r"""
class MaximumSubarray {
public:
    int maxSubArray(const std::vector<int>& nums) {
        int cur = nums[0], best = nums[0];
        for (int i = 1; i < std::ssize(nums); ++i) {
            cur = std::max(nums[i], cur + nums[i]);
            best = std::max(best, cur);
        }
        return best;
    }
};
""",
            trace=r"""
function run(a) {
  let cur = a[0], best = a[0], start = 0, bs = 0, be = 0;
  A.step('cur is the best sum of a subarray ending at the current index. Start with the first element.', A.arr('nums', a, { range: [0, 0] }), A.vars({ cur, best }));
  for (let i = 1; i < a.length; i++) {
    const prev = cur, fresh = a[i] > prev + a[i];
    if (fresh) { cur = a[i]; start = i; } else cur += a[i];
    const nb = cur > best;
    if (nb) { best = cur; bs = start; be = i; }
    A.step(fresh ? `The sum so far is ${prev}, which is negative, so ${a[i]} alone (${a[i]}) beats extending (${prev + a[i]}). Restart the subarray at index ${i}.${nb ? ' New best.' : ''}` : `Extend the subarray with ${a[i]}: cur = ${prev} + ${a[i]} = ${cur}.${nb ? ' New best.' : ''}`, A.arr('nums', a, { range: [start, i], hl: { [i]: fresh ? 'alt' : 'cur' } }), A.vars({ cur, best }));
  }
  A.step(`The best subarray is indices ${bs}..${be}, with sum ${best}.`, A.arr('nums', a, { range: [bs, be], hl: Object.fromEntries([...Array(be - bs + 1).keys()].map(t => [bs + t, 'ok'])) }), A.text('Result', best, 'ok'));
}
A.scenario('Classic', 'nums = [-2,1,-3,4,-1,2,1,-5,4]', () => run([-2, 1, -3, 4, -1, 2, 1, -5, 4]));
A.scenario('Edge: all negative', 'nums = [-3,-1,-2]', () => run([-3, -1, -2]));
""",
        ),
    ],
)
