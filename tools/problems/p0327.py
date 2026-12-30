"""327. Count of Range Sum"""

PROBLEM = dict(
    num=327,
    slug='count-of-range-sum',
    title='Count of Range Sum',
    diff='Hard',
    topic='Divide & Conquer',
    spec=r"""
Return how many subarrays have a sum in `[lower, upper]`.

**Example**
```
[-2,5,-1], lower = -2, upper = 2 → 3   (-2, -1, and all three together)
[0], lower = 0, upper = 0        → 1
```

**Constraints**
* `1 <= nums.length <= 10^5`, values in the `int` range
""",
    test=r"""
static CountRangeSums solution;

TEST(examples) {
    expectEqual(3, solution.countRangeSum({-2, 5, -1}, -2, 2));
    expectEqual(1, solution.countRangeSum({0}, 0, 0));
    expectEqual(0, solution.countRangeSum({2147483647, 2147483647}, -5, 5));
    expectEqual(6, solution.countRangeSum({0, 0, 0}, 0, 0));
}
""",
    versions=[
        dict(
            name='All subarrays',
            idea='Extend from each start and test every sum.',
            approach=r"""
**Brute force.** Use a `long long` for the sum. For 100 000 numbers, five billion sums are too many.

* Time: **O(n²)** — all pairs of borders.
* Space: **O(1)**
""",
            code=r"""
class CountRangeSums {
public:
    int countRangeSum(const std::vector<int>& nums, int lower, int upper) {
        int count = 0;
        for (int i = 0; i < std::ssize(nums); ++i) {
            long long sum = 0;
            for (int j = i; j < std::ssize(nums); ++j) {
                sum += nums[j];
                if (sum >= lower && sum <= upper) ++count;
            }
        }
        return count;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(a, L, U) {
  let c = 0; A.step(`Sums from ${L} to ${U} are wanted.`, A.arr('nums', a)); a.forEach((_, i) => { let s = 0; const S = a.map((x, j) => (j < i ? '' : (s += x))), h = {}; S.forEach((x, j) => { if (x !== '') { const o = x >= L && x <= U; if (o) c++; h[j] = o ? 'ok' : 'bad'; } }); A.step(`From index ${i}: ${Object.values(h).filter(x => x === 'ok').length} in the range.`, A.arr('nums', a, { hl: { [i]: 'cur' } }), A.arr('sum up to here', S, { hl: h }), A.vars({ count: c })); }); A.step(`${c} subarrays.`, A.text('Result', c, 'ok'));
}
A.scenario('Three numbers', 'from −2 to 2', () => run([-2, 5, -1], -2, 2));
A.scenario('Five numbers', 'from 1 to 4', () => run([3, -1, 2, -4, 5], 1, 4));
""",
        ),
        dict(
            name='Merge sort on prefix sums',
            idea='While merging, count the pairs of prefix sums whose difference lies in the range.',
            approach=r"""
**Pairs of prefix sums.** A subarray sum is `P[j] - P[i]` with `i < j`. Sort the prefix sums by merging. When both halves are sorted, all left ones still come from smaller indices. For the left ones in rising order, the right ones with a difference in the range form a window that only moves forward.

* Time: **O(n log n)** — linear counting and merging on each level.
* Space: **O(n)** — prefix sums and merge buffer.
""",
            code=r"""
class CountRangeSums {
public:
    int countRangeSum(const std::vector<int>& nums, int lower, int upper) {
        std::vector<long long> prefix(nums.size() + 1);
        for (int i = 0; i < std::ssize(nums); ++i) prefix[i + 1] = prefix[i] + nums[i];
        std::vector<long long> buffer(prefix.size());
        return sort(prefix, buffer, 0, static_cast<int>(prefix.size()), lower, upper);
    }

private:
    int sort(std::vector<long long>& p, std::vector<long long>& buffer, int from, int to, int lower, int upper) {
        if (to - from < 2) return 0;
        int mid = std::midpoint(from, to);
        int count = sort(p, buffer, from, mid, lower, upper) + sort(p, buffer, mid, to, lower, upper);
        for (int i = from, lo = mid, hi = mid; i < mid; ++i) {
            while (lo < to && p[lo] - p[i] < lower) ++lo;
            while (hi < to && p[hi] - p[i] <= upper) ++hi;
            count += hi - lo;
        }
        for (int i = from, l = from, r = mid; i < to; ++i)
            buffer[i] = r == to || (l < mid && p[l] <= p[r]) ? p[l++] : p[r++];
        std::copy_n(buffer.begin() + from, to - from, p.begin() + from);
        return count;
    }
};
""",
            trace=r"""
function run(a, L, U) {
  const P = [0]; a.forEach(x => P.push(P.at(-1) + x)); let c = 0; A.step(`Sums from ${L} to ${U} are wanted.`, A.arr('nums', a)); A.step('Each subarray sum is the difference of two prefix sums.', A.arr('prefix', P)); const f = (l, r) => { if (r - l < 2) return; const m = (l + r) >> 1; f(l, m); f(m, r); let n = 0; for (let i = l; i < m; i++) { const K = []; for (let j = m; j < r; j++) if (P[j] - P[i] >= L && P[j] - P[i] <= U) K.push(j); n += K.length; c += K.length; A.step(`Left ${P[i]}: right values from ${P[i] + L} to ${P[i] + U}: ${K.length}.`, A.arr('prefix', P, { range: [l, r - 1], hl: { [i]: 'cur', ...Object.fromEntries(K.map(j => [j, 'ok'])) } }), A.vars({ count: c })); } const s = P.slice(l, r).sort((x, y) => x - y); s.forEach((x, i) => (P[l + i] = x)); A.step(`Merge the places ${l} to ${r - 1}.`, A.arr('prefix', P, { range: [l, r - 1] }), A.vars({ count: c })); }; f(0, P.length); A.step(`${c} subarrays.`, A.text('Result', c, 'ok'));
}
A.scenario('Three numbers', 'from −2 to 2', () => run([-2, 5, -1], -2, 2));
A.scenario('Five numbers', 'from 1 to 4', () => run([3, -1, 2, -4, 5], 1, 4));
""",
        ),
    ],
)
