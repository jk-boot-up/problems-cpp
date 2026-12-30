"""1283. Find the Smallest Divisor Given a Threshold"""

PROBLEM = dict(
    num=1283,
    slug='find-the-smallest-divisor-given-a-threshold',
    title='Find the Smallest Divisor Given a Threshold',
    diff='Medium',
    topic='Binary Search',
    spec=r"""
Choose a positive integer divisor, divide every element of `nums` by it rounding **up**, and add the results. Return the smallest divisor
for which this sum is at most `threshold`.

**Example**
```
nums = [1,2,5,9], threshold = 6 → 5   (1 + 1 + 1 + 2 = 5)
nums = [44,22,33,11,1], threshold = 5 → 44
```

**Constraints**
* `1 <= nums.length <= 5 * 10^4 <= threshold <= 10^6`, `1 <= nums[i] <= 10^6`
""",
    test=r"""
static SmallestDivisor solution;

TEST(examples) {
    expectEqual(5, solution.smallestDivisor({1, 2, 5, 9}, 6));
    expectEqual(44, solution.smallestDivisor({44, 22, 33, 11, 1}, 5));
    expectEqual(1, solution.smallestDivisor({21212, 10101, 12121}, 1'000'000));
    expectEqual(3, solution.smallestDivisor({2, 3, 5, 7, 11}, 11));
    expectEqual(1'000'000, solution.smallestDivisor({1'000'000}, 1));
}
""",
    versions=[
        dict(
            name='Try one divisor after another',
            idea='Begin at 1 and raise the divisor until the sum is small enough.',
            approach=r"""
**Linear search.** The sum gets smaller with larger divisors, so the first divisor that fits is the smallest one. Large numbers with a small threshold need many attempts.

* Time: **O(n · M)** — up to `M` divisors, `M` is the largest number.
* Space: **O(1)**
""",
            code=r"""
class SmallestDivisor {
public:
    int smallestDivisor(const std::vector<int>& nums, int threshold) {
        int divisor = 1;
        while (sum(nums, divisor) > threshold) ++divisor;
        return divisor;
    }

private:
    long long sum(const std::vector<int>& nums, int divisor) {
        long long sum = 0;
        for (int x : nums) sum += (x + divisor - 1) / divisor;
        return sum;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(a, t) {
  A.step(`The sum may be at most ${t}.`, A.arr('nums', a)); for (let d = 1; ; d++) { const Q = a.map(x => Math.ceil(x / d)), s = Q.reduce((x, y) => x + y), o = s <= t; A.step(`Divisor ${d}: ${Q.join(' + ')} = ${s}${o ? ', small enough' : ', too large'}.`, A.arr('nums', a), A.arr('rounded up', Q, { hl: Object.fromEntries(Q.map((_, i) => [i, o ? 'ok' : 'bad'])) }), A.vars({ sum: s, threshold: t })); if (o) { A.step(`Smallest divisor ${d}.`, A.text('Result', d, 'ok')); return; } }
}
A.scenario('Threshold 6', '[1,2,5,9]', () => run([1, 2, 5, 9], 6));
A.scenario('Threshold 4', '[7,3,8]', () => run([7, 3, 8], 4));
""",
        ),
        dict(
            name='Binary search on the divisor',
            idea='The rounded-up quotient sum only shrinks as the divisor grows, so binary search for the first divisor that fits.',
            approach=r"""
**Monotone check.** A larger divisor never increases any `ceil(x / d)`, so the sum is non-increasing in `d`. Binary search `d` in
`1..max(nums)` (at `max`, every term is 1 and the sum is `n <= threshold`). `ceil(x / d)` is `(x + d - 1) / d`.

* Time: **O(n log M)** — `M = max(nums)`.
* Space: **O(1)**.
""",
            code=r"""
class SmallestDivisor {
public:
    int smallestDivisor(const std::vector<int>& nums, int threshold) {
        int lo = 1, hi = 1;
        for (int v : nums) hi = std::max(hi, v);
        while (lo < hi) {
            int mid = std::midpoint(lo, hi);
            long long sum = 0;
            for (int v : nums) sum += (v + mid - 1) / mid;
            if (sum <= threshold) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }
};
""",
            trace=r"""
function run(nums, t) {
  let lo = 1, hi = Math.max(...nums);
  A.step(`Search the divisor between ${lo} and ${hi}. Bigger divisors give smaller sums.`, A.arr('nums', nums), A.vars({ threshold: t, lo, hi }));
  while (lo < hi) {
    const mid = lo + Math.floor((hi - lo) / 2), parts = nums.map(v => Math.ceil(v / mid)), s = parts.reduce((a, b) => a + b, 0);
    A.step(`d = ${mid}: ${parts.join(' + ')} = ${s}, ${s <= t ? `within ${t}. Try smaller.` : `over ${t}. Go bigger.`}`, A.arr('ceil(x / d)', parts, { hl: Object.fromEntries(parts.map((_, i) => [i, s <= t ? 'ok' : 'bad'])) }), A.vars({ lo, hi, d: mid, sum: s }));
    if (s <= t) hi = mid; else lo = mid + 1;
  }
  A.step(`Smallest divisor: ${lo}.`, A.text('Result', lo, 'ok'));
}
A.scenario('Example', '[1,2,5,9], threshold 6', () => run([1, 2, 5, 9], 6));
""",
        ),
    ],
)
