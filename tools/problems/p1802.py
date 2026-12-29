"""1802. Maximum Value at a Given Index in a Bounded Array"""

PROBLEM = dict(
    num=1802,
    slug='maximum-value-at-a-given-index-in-a-bounded-array',
    title='Maximum Value at a Given Index in a Bounded Array',
    diff='Medium',
    topic='Binary Search',
    spec=r"""
Build an array of `n` positive integers in which neighbours differ by at most 1 and the sum is at most `maxSum`. Return the largest possible `nums[index]`.

**Example**
```
n = 4, index = 2, maxSum = 6  → 2   ([1,2,2,1] or [1,1,2,1])
n = 6, index = 1, maxSum = 10 → 3
```

**Constraints**
* `1 <= n <= maxSum <= 10^9`
""",
    test=r"""
static BoundedArrayMaximum solution;

TEST(examples) {
    expectEqual(2, solution.maxValue(4, 2, 6));
    expectEqual(3, solution.maxValue(6, 1, 10));
    expectEqual(24, solution.maxValue(1, 0, 24));
    expectEqual(7, solution.maxValue(3, 2, 18));
    expectEqual(1, solution.maxValue(5, 0, 5));
}
""",
    versions=[
        dict(
            name='Raise layer by layer',
            idea='Start with ones everywhere and put wider and wider layers below the peak.',
            approach=r"""
**Pyramid.** The first extra unit goes to the peak alone, the next layer covers three cells, then five, cut off at the borders. When a layer covers the whole array, the rest is divided by `n`.

* Time: **O(min(n, √maxSum))** — the layers get wider with each step; at most `n` until all cells are covered.
* Space: **O(1)**
""",
            code=r"""
class BoundedArrayMaximum {
public:
    int maxValue(int n, int index, int maxSum) {
        int value = 1, left = index, right = index, rest = maxSum - n;
        while (right - left + 1 < n && rest >= right - left + 1) {
            rest -= right - left + 1;
            ++value;
            left = std::max(0, left - 1);
            right = std::min(n - 1, right + 1);
        }
        return right - left + 1 == n ? value + rest / n : value;
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(n, x, s) {
  const a = new Array(n).fill(1); let l = x, r = x, q = s - n; A.step(`Ones everywhere: ${q} units are left.`, A.arr('nums', a, { hl: { [x]: 'cur' } }), A.vars({ rest: q })); while (r - l + 1 < n && q >= r - l + 1) { q -= r - l + 1; for (let i = l; i <= r; i++) a[i]++; A.step(`Raise ${r - l + 1} cell${r > l ? 's' : ''}.`, A.arr('nums', a, { range: [l, r], hl: { [x]: 'ok' } }), A.vars({ rest: q })); l = Math.max(0, l - 1); r = Math.min(n - 1, r + 1); } if (r - l + 1 === n) { const k = Math.floor(q / n); for (let i = 0; i < n; i++) a[i] += k; A.step(`The layers cover everything: raise all by ⌊${q} / ${n}⌋ = ${k}.`, A.arr('nums', a, { hl: { [x]: 'ok' } }), A.vars({ rest: q - k * n })); } else A.step(`${q} unit${q === 1 ? ' is' : 's are'} not enough for ${r - l + 1} cells.`, A.arr('nums', a), A.vars({ rest: q })); A.step(`Largest value: ${a[x]}.`, A.text('Result', a[x], 'ok'));
}
A.scenario('Six cells', 'n = 6, index = 1, maxSum = 10', () => run(6, 1, 10));
A.scenario('Whole array covered', 'n = 3, index = 2, maxSum = 18', () => run(3, 2, 18));
""",
        ),
        dict(
            name='Search the peak value',
            idea='Fall by 1 on both sides of the peak, down to 1; the sum of this shape is a formula.',
            approach=r"""
**Smallest sum for a given peak.** With peak `v`, the cheapest array falls by 1 per step and stays at 1. On a side with `len` cells, this is an arithmetic series: `v - 1, v - 2, …`, possibly filled up with ones. The sum grows with `v`, so search the largest `v` that is affordable.

* Time: **O(log maxSum)** — each test takes constant time.
* Space: **O(1)**
""",
            code=r"""
class BoundedArrayMaximum {
public:
    int maxValue(int n, int index, int maxSum) {
        int lo = 1, hi = maxSum;
        while (lo < hi) {
            int v = hi - (hi - lo) / 2;
            if (v + side(v, index) + side(v, n - 1 - index) <= maxSum) lo = v;
            else hi = v - 1;
        }
        return lo;
    }

private:
    long long side(long long peak, long long length) {
        long long falling = std::min(peak - 1, length);
        return falling * (peak - 1 + peak - falling) / 2 + (length - falling);
    }
};
""",
            trace=r"""
function run(n, x, s) {
  let l = 1, h = s; A.step(`Which value at index ${x} is possible with the sum ${s}?`, A.vars({ low: l, high: h })); while (l < h) { const v = h - Math.floor((h - l) / 2), a = [...Array(n).keys()].map(i => Math.max(1, v - Math.abs(i - x))), t = a.reduce((p, q) => p + q), o = t <= s; A.step(`Peak ${v}: the smallest sum is ${t}. ${o ? 'Possible, try more.' : 'Too much.'}`, A.arr('nums', a, { hl: { [x]: o ? 'ok' : 'bad' } }), A.vars({ low: l, high: h, sum: t })); if (o) l = v; else h = v - 1; } A.step(`Largest value: ${l}.`, A.arr('nums', [...Array(n).keys()].map(i => Math.max(1, l - Math.abs(i - x))), { hl: { [x]: 'ok' } }), A.text('Result', l, 'ok'));
}
A.scenario('Six cells', 'n = 6, index = 1, maxSum = 10', () => run(6, 1, 10));
A.scenario('Peak at the end', 'n = 3, index = 2, maxSum = 18', () => run(3, 2, 18));
""",
        ),
    ],
)
