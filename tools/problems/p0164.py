"""164. Maximum Gap"""

PROBLEM = dict(
    num=164,
    slug='maximum-gap',
    title='Maximum Gap',
    diff='Medium',
    topic='Sorting',
    spec=r"""
Return the largest difference between two neighbours in the sorted order of `nums`, or 0 for fewer than two elements. Linear time and space are required.

**Example**
```
[3,6,9,1] → 3
[10]      → 0
```

**Constraints**
* `1 <= nums.length <= 10^5`, `0 <= nums[i] <= 10^9`
""",
    test=r"""
static MaximumGap solution;

TEST(examples) {
    expectEqual(3, solution.maximumGap({3, 6, 9, 1}));
    expectEqual(0, solution.maximumGap({10}));
    expectEqual(0, solution.maximumGap({5, 5, 5}));
    expectEqual(999999999, solution.maximumGap({1, 1000000000}));
    expectEqual(9, solution.maximumGap({15, 1, 24, 3, 6, 2}));
}
""",
    versions=[
        dict(
            name='Sort with the library',
            idea='Sort a copy and compare neighbours.',
            approach=r"""
**Simplest version.** Slightly more than linear time, but only a few lines.

* Time: **O(n log n)** — sorting.
* Space: **O(n)** — the copy.
""",
            code=r"""
class MaximumGap {
public:
    int maximumGap(const std::vector<int>& nums) {
        std::vector<int> a = nums;
        std::sort(a.begin(), a.end());
        int gap = 0;
        for (int i = 1; i < std::ssize(a); ++i) gap = std::max(gap, a[i] - a[i - 1]);
        return gap;
    }
};
""",
            tc='nlogn',
            sc='n',
            trace=r"""
function run(a) {
  const x = a.slice().sort((p, q) => p - q); let g = 0; A.step('Sort a copy.', A.arr('nums', a), A.arr('sorted', x)); for (let i = 1; i < x.length; i++) { const d = x[i] - x[i - 1], w = d > g; g = Math.max(g, d); A.step(`${x[i]} − ${x[i - 1]} = ${d}.`, A.arr('sorted', x, { hl: { [i - 1]: w ? 'ok' : 'cur', [i]: w ? 'ok' : 'cur' } }), A.vars({ 'largest gap': g })); } A.step(`Largest gap: ${g}.`, A.text('Result', g, 'ok'));
}
A.scenario('Two digits', '6 numbers', () => run([15, 1, 24, 3, 6, 2]));
""",
        ),
        dict(
            name='Radix sort',
            idea='Sort digit by digit in linear time and compare neighbours.',
            approach=r"""
**Two passes of 16 bits.** Counting sort by the lower half of the bits, then by the upper half; since it is stable, the array is sorted afterwards. Numbers up to 10^9 fit into 30 bits.

* Time: **O(n)** — two passes with 65536 counters.
* Space: **O(n)** — the second array and the counters.
""",
            code=r"""
class MaximumGap {
public:
    int maximumGap(const std::vector<int>& nums) {
        std::vector<int> a = nums;
        for (int shift = 0; shift < 32; shift += 16) {
            std::vector<int> start((1 << 16) + 1);
            std::vector<int> out(a.size());
            for (int x : a) ++start[((x >> shift) & 0xFFFF) + 1];
            for (int i = 1; i < std::ssize(start); ++i) start[i] += start[i - 1];
            for (int x : a) out[start[(x >> shift) & 0xFFFF]++] = x;
            a = std::move(out);
        }
        int gap = 0;
        for (int i = 1; i < std::ssize(a); ++i) gap = std::max(gap, a[i] - a[i - 1]);
        return gap;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(a) {
  let x = a.slice(); const D = String(Math.max(...a)).length; A.step('Sort by one digit after another, starting with the last one. (The program uses 16 bits at a time.)', A.arr('nums', x)); for (let d = 0; d < D; d++) { const q = v => Math.floor(v / 10 ** d) % 10, B = [...Array(10)].map(() => []); x.forEach(v => B[q(v)].push(v)); A.step(`Distribute by the ${['ones', 'tens', 'hundreds'][d]} digit.`, A.arr('nums', x), A.arr('digit 0 to 9', B.map(b => b.join(', ')))); x = B.flat(); A.step('Collect them in order.', A.arr('nums', x)); } let g = 0, at = 1; for (let i = 1; i < x.length; i++) if (x[i] - x[i - 1] > g) { g = x[i] - x[i - 1]; at = i; } A.step(`Sorted. The largest gap is between ${x[at - 1]} and ${x[at]}.`, A.arr('nums', x, { hl: { [at - 1]: 'ok', [at]: 'ok' } })); A.step(`Largest gap: ${g}.`, A.text('Result', g, 'ok'));
}
A.scenario('Two digits', '6 numbers', () => run([15, 1, 24, 3, 6, 2]));
""",
        ),
        dict(
            name='Buckets smaller than the gap',
            idea='With buckets of the average gap size, the largest gap never lies inside a bucket.',
            approach=r"""
**Pigeonhole.** `n` numbers between `min` and `max` have a largest gap of at least `(max - min) / (n - 1)`. Choose this (rounded down, at least 1) as the bucket width. Numbers in the same bucket are closer than that or equal to at most width - 1 apart, so only gaps between buckets matter: store the minimum and maximum of each and compare the maximum of one with the minimum of the next non-empty one.

* Time: **O(n)** — one pass over the numbers, one over at most about 2n buckets.
* Space: **O(n)** — two values per bucket.
""",
            code=r"""
class MaximumGap {
public:
    int maximumGap(const std::vector<int>& nums) {
        int min = INT_MAX, max = 0;
        for (int x : nums) {
            min = std::min(min, x);
            max = std::max(max, x);
        }
        if (min == max) return 0;
        int width = std::max(1, (max - min) / (static_cast<int>(nums.size()) - 1)), buckets = (max - min) / width + 1;
        std::vector<int> low(buckets);
        std::vector<int> high(buckets);
        std::fill(low.begin(), low.end(), -1);
        for (int x : nums) {
            int b = (x - min) / width;
            low[b] = low[b] < 0 ? x : std::min(low[b], x);
            high[b] = std::max(high[b], x);
        }
        int gap = 0, last = min;
        for (int b = 0; b < buckets; ++b) {
            if (low[b] < 0) continue;
            gap = std::max(gap, low[b] - last);
            last = high[b];
        }
        return gap;
    }
};
""",
            trace=r"""
function run(a) {
  const mn = Math.min(...a), mx = Math.max(...a), w = Math.max(1, Math.floor((mx - mn) / (a.length - 1))), k = Math.floor((mx - mn) / w) + 1, B = [...Array(k)].map(() => []); const T = B.map((_, i) => `${mn + i * w}–${mn + i * w + w - 1}`), V = h => [A.arr('bucket range', T, { noIdx: true, hl: h }), A.arr('min … max', B.map(b => (b.length ? `${Math.min(...b)} … ${Math.max(...b)}` : '')), { noIdx: true, hl: h })]; A.step(`From ${mn} to ${mx}: the largest gap is at least ${w}. Use buckets of this width.`, A.arr('nums', a), V({})); a.forEach((x, i) => { const b = Math.floor((x - mn) / w); B[b].push(x); A.step(`${x} goes to bucket ${T[b]}.`, A.arr('nums', a, { hl: { [i]: 'cur' } }), V({ [b]: 'ok' })); }); let g = 0, l = 0; for (let i = 1; i < k; i++) { if (!B[i].length) continue; const p = Math.max(...B[l]), q = Math.min(...B[i]); g = Math.max(g, q - p); A.step(`Gap from ${p} to ${q}: ${q - p}.`, V({ [l]: 'alt', [i]: 'cur' }), A.vars({ 'largest gap': g })); l = i; } A.step(`Largest gap: ${g}.`, A.text('Result', g, 'ok'));
}
A.scenario('Four numbers', '[3,6,9,1]', () => run([3, 6, 9, 1]));
A.scenario('Empty buckets', '6 numbers', () => run([15, 1, 24, 3, 6, 2]));
""",
        ),
    ],
)
