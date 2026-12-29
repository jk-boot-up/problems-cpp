"""2918. Minimum Equal Sum of Two Arrays After Replacing Zeros"""

PROBLEM = dict(
    num=2918,
    slug='minimum-equal-sum-of-two-arrays-after-replacing-zeros',
    title='Minimum Equal Sum of Two Arrays After Replacing Zeros',
    diff='Medium',
    topic='Greedy',
    spec=r"""
Replace every 0 in both arrays by a positive integer so that both have the same sum. Return the smallest possible sum or -1.

**Example**
```
[3,2,0,1,0] and [6,5,0] → 12
[2,0,2,0] and [1,4]     → -1
```

**Constraints**
* up to `10^5` elements, values up to `10^6`
""",
    test=r"""
static MinimumEqualSum solution;

TEST(examples) {
    expectEqual(12LL, solution.minSum({3, 2, 0, 1, 0}, {6, 5, 0}));
    expectEqual(-1LL, solution.minSum({2, 0, 2, 0}, {1, 4}));
    expectEqual(5LL, solution.minSum({1, 4}, {5}));
    expectEqual(8LL, solution.minSum({0, 1}, {8}));
}
""",
    versions=[
        dict(
            name='Really fill in the numbers',
            idea='Write ones for all zeros, then give the missing amount to one former zero.',
            approach=r"""
**Construction.** Copy both arrays with ones instead of zeros and compare the sums. The smaller side adds the difference to the position of its last zero. If there is no zero, it cannot be raised. This also shows how the arrays look in the end.

* Time: **O(n + m)** — a few passes.
* Space: **O(n + m)** — the copies.
""",
            code=r"""
class MinimumEqualSum {
public:
    long long minSum(const std::vector<int>& nums1, const std::vector<int>& nums2) {
        std::vector<long long> a = fill(nums1);
        std::vector<long long> b = fill(nums2);
        long long sumA = std::accumulate(a.begin(), a.end(), 0LL), sumB = std::accumulate(b.begin(), b.end(), 0LL);
        std::vector<int> nums = sumA < sumB ? nums1 : nums2;
        std::vector<long long> smaller = sumA < sumB ? a : b;
        long long missing = std::abs(sumA - sumB);
        int zero = std::ssize(nums) - 1;
        while (zero >= 0 && nums[zero] != 0) --zero;
        if (missing > 0 && zero < 0) return -1;
        if (missing > 0) smaller[zero] += missing;
        return std::accumulate(smaller.begin(), smaller.end(), 0LL);
    }

private:
    std::vector<long long> fill(const std::vector<int>& nums) {
        std::vector<long long> filled(nums.size());
        for (int i = 0; i < std::ssize(nums); ++i) filled[i] = nums[i] == 0 ? 1 : nums[i];
        return filled;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(a, b) {
  const F = v => v.map(x => x || 1), Z = v => Object.fromEntries(v.map((x, i) => [i, x ? '' : 'cur'])), s = v => v.reduce((x, y) => x + y); const p = F(a), q = F(b); A.step('The arrays.', A.arr('nums1', a, { hl: Z(a) }), A.arr('nums2', b, { hl: Z(b) })); A.step(`Write ones: the sums are ${s(p)} and ${s(q)}.`, A.arr('nums1', p, { hl: Z(a) }), A.arr('nums2', q, { hl: Z(b) })); const f = s(p) < s(q), n = f ? a : b, w = f ? p : q, d = Math.abs(s(p) - s(q)), z = n.lastIndexOf(0); A.step(d ? `nums${f ? 1 : 2} needs ${d} more.` : 'The sums are already equal.', A.arr(`nums${f ? 1 : 2}`, w), A.vars({ missing: d })); if (d && z < 0) { A.step('There was no zero: nothing can be raised.', A.arr(`nums${f ? 1 : 2}`, w, { hl: Object.fromEntries(w.map((_, i) => [i, 'bad'])) })); A.step('Impossible.', A.text('Result', -1, 'bad')); return; } if (d) { w[z] += d; A.step(`The last former zero becomes ${w[z]}.`, A.arr('nums1', p, { hl: f ? { [z]: 'ok' } : {} }), A.arr('nums2', q, { hl: f ? {} : { [z]: 'ok' } })); } A.step(`Both sums are ${s(w)}.`, A.text('Result', s(w), 'ok'));
}
A.scenario('Both have zeros', '[3,2,0,1,0] and [6,5,0]', () => run([3, 2, 0, 1, 0], [6, 5, 0]));
A.scenario('Fixed sum too small', '[2,0,2,0] and [1,4]', () => run([2, 0, 2, 0], [1, 4]));
""",
        ),
        dict(
            name='Compare the smallest sums',
            idea='Replace each zero by 1 first; whoever has the smaller sum needs a zero to catch up.',
            approach=r"""
**Lower bounds.** With ones in place of all zeros, each array has its smallest possible sum. No common sum can be below the larger of both. The array with the smaller sum can be raised to any higher value if it has at least one zero; otherwise its sum is fixed.

* Time: **O(n + m)** — one pass over each array.
* Space: **O(1)**
""",
            code=r"""
class MinimumEqualSum {
public:
    long long minSum(const std::vector<int>& nums1, const std::vector<int>& nums2) {
        long long a = smallest(nums1), b = smallest(nums2);
        if ((a < b && !hasZero(nums1)) || (b < a && !hasZero(nums2))) return -1;
        return std::max(a, b);
    }

private:
    long long smallest(const std::vector<int>& nums) {
        long long sum = 0;
        for (int x : nums) sum += std::max(x, 1);
        return sum;
    }

    bool hasZero(const std::vector<int>& nums) {
        for (int x : nums)
            if (x == 0) return true;
        return false;
    }
};
""",
            trace=r"""
function run(a, b) {
  A.step('Replace the zeros so that both sums are equal.', A.arr('nums1', a), A.arr('nums2', b)); const S = [a, b].map((v, k) => { const z = v.filter(x => !x).length, w = v.map(x => Math.max(x, 1)), s = w.reduce((x, y) => x + y); A.step(`nums${k + 1}: ${z} zero${z === 1 ? '' : 's'}, smallest sum ${s}.`, A.arr(`nums${k + 1} with ones`, w, { hl: Object.fromEntries(v.map((x, i) => [i, x ? '' : 'cur'])) })); return { s, z, v, w }; }); const [x, y] = S, l = x.s < y.s ? 0 : 1, L = S[l], H = S[1 - l]; if (x.s === y.s) A.step('Both smallest sums are equal.', A.vars({ 'sum 1': x.s, 'sum 2': y.s })); else { A.step(`nums${l + 1} must be raised by ${H.s - L.s}.`, A.vars({ 'sum 1': x.s, 'sum 2': y.s })); if (!L.z) { A.step('It has no zero, so its sum is fixed.', A.arr(`nums${l + 1}`, L.v)); A.step('Impossible.', A.text('Result', -1, 'bad')); return; } const i = L.v.indexOf(0), w = L.w.slice(); w[i] += H.s - L.s; A.step(`One of its zeros takes the difference: ${w[i]} instead of 1.`, A.arr(`nums${l + 1}`, w, { hl: { [i]: 'ok' } })); } A.step(`Smallest equal sum: ${H.s}.`, A.text('Result', Math.max(x.s, y.s), 'ok'));
}
A.scenario('Both have zeros', '[3,2,0,1,0] and [6,5,0]', () => run([3, 2, 0, 1, 0], [6, 5, 0]));
A.scenario('Fixed sum too small', '[2,0,2,0] and [1,4]', () => run([2, 0, 2, 0], [1, 4]));
""",
        ),
    ],
)
