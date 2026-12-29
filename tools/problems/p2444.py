"""2444. Count Subarrays With Fixed Bounds"""

PROBLEM = dict(
    num=2444,
    slug='count-subarrays-with-fixed-bounds',
    title='Count Subarrays With Fixed Bounds',
    diff='Hard',
    topic='Sliding Window',
    spec=r"""
Return the number of contiguous subarrays of `nums` whose minimum is `minK` and whose maximum is `maxK`.

**Example**
```
[1,3,5,2,7,5], minK = 1, maxK = 5 → 2
[1,1,1,1],     minK = 1, maxK = 1 → 10
```

**Constraints**
* `2 <= nums.length <= 10^5`
""",
    test=r"""
static FixedBoundSubarrays solution;

TEST(examples) {
    expectEqual(2LL, solution.countSubarrays({1, 3, 5, 2, 7, 5}, 1, 5));
    expectEqual(10LL, solution.countSubarrays({1, 1, 1, 1}, 1, 1));
    expectEqual(0LL, solution.countSubarrays({4, 3}, 3, 5));
    expectEqual(4LL, solution.countSubarrays({2, 1, 5, 3}, 1, 5));
}
""",
    versions=[
        dict(
            name='Running minimum and maximum',
            idea='Extend every start and compare minimum and maximum with the bounds.',
            approach=r"""
**Brute force.** For each start, update the minimum and maximum while moving the end, and stop at a value out of bounds.

* Time: **O(n²)** — every start and end.
* Space: **O(1)**
""",
            code=r"""
class FixedBoundSubarrays {
public:
    long long countSubarrays(const std::vector<int>& nums, int minK, int maxK) {
        long long total = 0;
        for (int i = 0; i < std::ssize(nums); ++i) {
            int min = nums[i], max = nums[i];
            for (int j = i; j < std::ssize(nums); ++j) {
                min = std::min(min, nums[j]);
                max = std::max(max, nums[j]);
                if (min < minK || max > maxK) break;
                if (min == minK && max == maxK) ++total;
            }
        }
        return total;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(a, lo, hi) {
  let t = 0; A.step('Extend each start until a value is out of bounds.', A.arr('nums', a));
  a.forEach((_, i) => { let m = Infinity, M = -Infinity, j = i, c = 0; for (; j < a.length; j++) { m = Math.min(m, a[j]); M = Math.max(M, a[j]); if (m < lo || M > hi) break; if (m === lo && M === hi) c++; } t += c; A.step(`Start ${i}: ${c} match${c === 1 ? '' : 'es'}${j < a.length ? `, stopped by ${a[j]}` : ''}.`, A.arr('nums', a, { ...(j > i ? { range: [i, j - 1] } : {}), hl: { [i]: c ? 'ok' : 'cur', ...(j < a.length ? { [j]: 'bad' } : {}) } }), A.vars({ total: t })); });
  A.step(`Total: ${t}.`, A.text('Result', t, 'ok'));
}
A.scenario('One forbidden value', '[1,3,5,2,7,5]', () => run([1, 3, 5, 2, 7, 5], 1, 5));
""",
        ),
        dict(
            name='Three last positions',
            idea='A start works if it is after the last forbidden value and not after the last minK or the last maxK.',
            approach=r"""
**Count the starts.** For every end, remember the last positions of `minK`, of `maxK`, and of a value outside the bounds. A start must include both bounds, so it is at most the smaller of the first two, and it must lie after the forbidden value.

* Time: **O(n)** — one pass.
* Space: **O(1)** — three positions.
""",
            code=r"""
class FixedBoundSubarrays {
public:
    long long countSubarrays(const std::vector<int>& nums, int minK, int maxK) {
        long long total = 0;
        int lastMin = -1, lastMax = -1, lastBad = -1;
        for (int i = 0; i < std::ssize(nums); ++i) {
            if (nums[i] == minK) lastMin = i;
            if (nums[i] == maxK) lastMax = i;
            if (nums[i] < minK || nums[i] > maxK) lastBad = i;
            total += std::max(0, std::min(lastMin, lastMax) - lastBad);
        }
        return total;
    }
};
""",
            trace=r"""
function run(a, lo, hi) {
  let m = -1, M = -1, b = -1, t = 0; A.step(`Look for subarrays with minimum ${lo} and maximum ${hi}.`, A.arr('nums', a));
  a.forEach((x, i) => { if (x === lo) m = i; if (x === hi) M = i; const bad = x < lo || x > hi; if (bad) b = i; const c = Math.max(0, Math.min(m, M) - b); t += c; A.step(bad ? `${x} is out of bounds: every subarray must start after it.` : c ? `Ending at ${i}, starts ${b + 1} to ${Math.min(m, M)} work: add ${c}.` : `Ending at ${i}: ${lo} or ${hi} is still missing.`, A.arr('nums', a, { ...(c ? { range: [b + 1, i] } : {}), hl: { ...(b >= 0 ? { [b]: 'bad' } : {}), ...(m > b ? { [m]: 'alt' } : {}), ...(M > b ? { [M]: 'sel' } : {}), ...(bad ? {} : { [i]: c ? 'ok' : 'cur' }) } }), A.vars({ lastMin: m, lastMax: M, lastBad: b, total: t })); });
  A.step(`Total: ${t}.`, A.text('Result', t, 'ok'));
}
A.scenario('One forbidden value', '[1,3,5,2,7,5]', () => run([1, 3, 5, 2, 7, 5], 1, 5));
A.scenario('Equal bounds', '[1,1,1,1]', () => run([1, 1, 1, 1], 1, 1));
""",
        ),
    ],
)
