"""643. Maximum Average Subarray I"""

PROBLEM = dict(
    num=643,
    slug='maximum-average-subarray-i',
    title='Maximum Average Subarray I',
    diff='Easy',
    topic='Sliding Window',
    spec=r"""
Find the contiguous subarray of length `k` with the maximum average and return that average.

**Example**
```
nums = [1,12,-5,-6,50,3], k = 4 → 12.75
```

**Constraints**
* `1 <= k <= n <= 10^5`
""",
    test=r"""
static MaximumAverageSubarray solution;

TEST(examples) {
    expectNear(12.75, solution.findMaxAverage({1, 12, -5, -6, 50, 3}, 4), 1e-9);
    expectNear(5.0, solution.findMaxAverage({5}, 1), 1e-9);
}
""",
    versions=[
        dict(
            name='Sum each window again',
            idea='Add k numbers for every start.',
            approach=r"""
**Brute force.** Neighbouring windows share `k - 1` numbers, but all of them are added again. Dividing once at the end is enough, because the largest sum has the largest average.

* Time: **O(n · k)** — `k` additions per window.
* Space: **O(1)**
""",
            code=r"""
class MaximumAverageSubarray {
public:
    double findMaxAverage(const std::vector<int>& nums, int k) {
        int best = INT_MIN;
        for (int start = 0; start + k <= std::ssize(nums); ++start) {
            int sum = 0;
            for (int i = start; i < start + k; ++i) sum += nums[i];
            best = std::max(best, sum);
        }
        return static_cast<double>(best) / k;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(a, k) {
  let b = -Infinity; A.step(`Windows with ${k} numbers.`, A.arr('nums', a)); for (let i = 0; i + k <= a.length; i++) { const w = a.slice(i, i + k), s = w.reduce((x, y) => x + y), n = s > b; b = Math.max(b, s); A.step(`${w.join(' + ')} = ${s}${n ? ', a new maximum' : ''}.`, A.arr('nums', a, { range: [i, i + k - 1], hl: Object.fromEntries(w.map((_, j) => [i + j, n ? 'ok' : 'sel'])) }), A.vars({ sum: s, best: b })); } A.step(`${b} / ${k} = ${b / k}.`, A.text('Result', b / k, 'ok'));
}
A.scenario('Four numbers per window', 'k = 4', () => run([1, 12, -5, -6, 50, 3], 4));
A.scenario('Two numbers per window', 'k = 2', () => run([4, -1, 3, 5, 0], 2));
""",
        ),
        dict(
            name='Fixed sliding window',
            idea='Slide a window of size k, adding the new element and dropping the old one.',
            approach=r"""
**Rolling sum.** Sum the first `k` values, then for each step add `nums[i]` and subtract `nums[i - k]`; keep the largest sum.

* Time: **O(n)** — one pass.
* Space: **O(1)** — a running sum.
""",
            code=r"""
class MaximumAverageSubarray {
public:
    double findMaxAverage(const std::vector<int>& nums, int k) {
        long long sum = 0;
        for (int i = 0; i < k; ++i) sum += nums[i];
        long long best = sum;
        for (int i = k; i < std::ssize(nums); ++i) {
            sum += nums[i] - nums[i - k];
            best = std::max(best, sum);
        }
        return static_cast<double>(best) / k;
    }
};
""",
            trace=r"""
function run(a, k) {
  let sum = a.slice(0, k).reduce((s, x) => s + x, 0), best = sum, bi = 0;
  A.step(`The first window of ${k} sums to ${sum}.`, A.arr('nums', a, { range: [0, k - 1] }), A.vars({ sum, best }));
  for (let i = k; i < a.length; i++) {
    sum += a[i] - a[i - k]; if (sum > best) { best = sum; bi = i - k + 1; }
    A.step(`Slide: add ${a[i]}, drop ${a[i - k]}. Sum ${sum}.`, A.arr('nums', a, { range: [i - k + 1, i], hl: { [i]: 'ok', [i - k]: 'bad' } }), A.vars({ sum, best }));
  }
  A.step(`Best window sum ${best}, average ${best / k}.`, A.arr('nums', a, { range: [bi, bi + k - 1] }), A.text('Result', best / k, 'ok'));
}
A.scenario('Classic', 'nums = [1,12,-5,-6,50,3], k = 4', () => run([1, 12, -5, -6, 50, 3], 4));
""",
        ),
    ],
)
