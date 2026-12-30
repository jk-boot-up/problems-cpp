"""209. Minimum Size Subarray Sum"""

PROBLEM = dict(
    num=209,
    slug='minimum-size-subarray-sum',
    title='Minimum Size Subarray Sum',
    diff='Medium',
    topic='Sliding Window',
    spec=r"""
Given positive integers `nums` and a positive `target`, return the minimal length of a contiguous subarray whose sum is
**at least** `target`. Return `0` if no such subarray exists.

**Example 1**
```
Input:  target = 7, nums = [2,3,1,2,4,3]
Output: 2   ([4,3])
```

**Example 2**
```
Input:  target = 11, nums = [1,1,1,1,1,1,1,1]
Output: 0
```

**Constraints**
* `1 <= target <= 10^9`
* `1 <= nums.length <= 10^5`, `1 <= nums[i] <= 10^4`
""",
    test=r"""
static MinimumSizeSubarraySum solution;

TEST(example1) { expectEqual(2, solution.minSubArrayLen(7, {2, 3, 1, 2, 4, 3})); }

TEST(singleElementSuffices) { expectEqual(1, solution.minSubArrayLen(4, {1, 4, 4})); }

TEST(impossible) { expectEqual(0, solution.minSubArrayLen(11, {1, 1, 1, 1, 1, 1, 1, 1})); }
""",
    versions=[
        dict(
            name='Prefix sums + binary search',
            idea='With prefix sums, for each start binary-search the first end whose window sum reaches the target.',
            approach=r"""
**Prefix sums.** `pre[i]` = sum of the first `i` values (increasing, since all values are positive). For each `i`,
binary-search the smallest `j` with `pre[j] - pre[i] >= target`; the window length is `j - i`.

* Time: **O(n log n)** — n binary searches.
* Space: **O(n)** — the prefix-sum array.
""",
            code=r"""
class MinimumSizeSubarraySum {
public:
    int minSubArrayLen(int target, const std::vector<int>& nums) {
        int n = std::ssize(nums);
        std::vector<int> pre(n + 1);
        for (int i = 0; i < n; ++i) pre[i + 1] = pre[i] + nums[i];
        int best = INT_MAX;
        for (int i = 0; i < n; ++i) {
            int lo = i + 1, hi = n;
            while (lo < hi) {
                int mid = std::midpoint(lo, hi);
                if (pre[mid] - pre[i] >= target) hi = mid;
                else lo = mid + 1;
            }
            if (pre[lo] - pre[i] >= target) best = std::min(best, lo - i);
        }
        return best == INT_MAX ? 0 : best;
    }
};
""",
            trace=r"""
function run(target, a) {
  const n = a.length, pre = [0];
  a.forEach(x => pre.push(pre[pre.length - 1] + x));
  A.step('Build prefix sums: pre[j] − pre[i] is the sum of nums[i..j−1]. They only increase, so we can binary-search them.', A.arr('nums', a), A.arr('pre', pre));
  let best = Infinity;
  for (let i = 0; i < n; i++) {
    let lo = i + 1, hi = n;
    while (lo < hi) { const mid = (lo + hi) >> 1; if (pre[mid] - pre[i] >= target) hi = mid; else lo = mid + 1; }
    const ok = pre[lo] - pre[i] >= target;
    if (ok) best = Math.min(best, lo - i);
    A.step(ok ? `Starting at ${i}, the first end that reaches ${target} is ${lo}, a window of length ${lo - i}.` : `Starting at ${i}, no window reaches ${target}.`, A.arr('pre', pre, { hl: { [i]: 'sel', [lo]: ok ? 'ok' : 'bad' } }), A.arr('nums', a, { range: ok ? [i, lo - 1] : [i, n - 1] }), A.vars({ best: best === Infinity ? '∞' : best }));
  }
  A.step(`Minimal length: ${best === Infinity ? 0 : best}.`, A.text('Result', best === Infinity ? 0 : best, 'ok'));
}
A.scenario('Classic', 'target = 7, nums = [2,3,1,2,4,3]', () => run(7, [2, 3, 1, 2, 4, 3]));
""",
        ),
        dict(
            name='Sliding window',
            idea='Grow the window to the right until the sum reaches the target, then shrink it from the left while it still does.',
            approach=r"""
**Sliding window.** Extend `right` and add `nums[right]` to `sum`. While `sum >= target`, record the window length and remove
`nums[left]`, moving `left` forward. All values are positive, so shrinking always lowers the sum.

* Time: **O(n)** — each index enters and leaves the window at most once.
* Space: **O(1)** — the window bounds and the running sum.
""",
            code=r"""
class MinimumSizeSubarraySum {
public:
    int minSubArrayLen(int target, const std::vector<int>& nums) {
        int left = 0, sum = 0, best = INT_MAX;
        for (int right = 0; right < std::ssize(nums); ++right) {
            sum += nums[right];
            while (sum >= target) {
                best = std::min(best, right - left + 1);
                sum -= nums[left++];
            }
        }
        return best == INT_MAX ? 0 : best;
    }
};
""",
            trace=r"""
function run(target, a) {
  let left = 0, sum = 0, best = Infinity;
  A.step(`Find the shortest window whose sum is at least ${target}. The window grows on the right and shrinks on the left.`, A.arr('nums', a), A.vars({ target, sum, best: '∞' }));
  for (let right = 0; right < a.length; right++) {
    sum += a[right];
    A.step(`Add nums[${right}] = ${a[right]}. The window sum is ${sum}.${sum >= target ? ' That reaches the target.' : ''}`, A.arr('nums', a, { range: [left, right], ptr: [[left, 'L'], [right, 'R']], hl: { [right]: 'cur' } }), A.vars({ target, sum, best: best === Infinity ? '∞' : best }));
    while (sum >= target) {
      best = Math.min(best, right - left + 1);
      A.step(`The window from ${left} to ${right} has length ${right - left + 1}, so best is ${best}. Try shrinking: remove ${a[left]}.`, A.arr('nums', a, { range: [left, right], ptr: [[left, 'L'], [right, 'R']], hl: { [left]: 'bad' } }), A.vars({ target, sum, best }));
      sum -= a[left++];
    }
  }
  const res = best === Infinity ? 0 : best;
  A.step(res ? `The minimal length is ${res}.` : `No window ever reaches ${target}, so the answer is 0.`, A.arr('nums', a), A.text('Result', res, res ? 'ok' : 'bad'));
}
A.scenario('Classic', 'target = 7, nums = [2,3,1,2,4,3]', () => run(7, [2, 3, 1, 2, 4, 3]));
A.scenario('Edge: impossible', 'target = 11, nums = [1,1,1,1,1]', () => run(11, [1, 1, 1, 1, 1]));
""",
        ),
    ],
)
