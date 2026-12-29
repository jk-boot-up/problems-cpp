"""2333. Minimum Sum of Squared Difference"""

PROBLEM = dict(
    num=2333,
    slug='minimum-sum-of-squared-difference',
    title='Minimum Sum of Squared Difference',
    diff='Medium',
    topic='Greedy',
    spec=r"""
Change elements of `nums1` by ±1 at most `k1` times and elements of `nums2` at most `k2` times. Return the smallest possible sum of `(nums1[i] - nums2[i])²`.

**Example**
```
[1,2,3,4], [2,10,20,19], k1 = 0, k2 = 0 → 579
[1,4,10,12], [5,8,6,9], k1 = 1, k2 = 1  → 43
```

**Constraints**
* `n <= 10^5`, values up to `10^5`, `k1, k2 <= 10^9`
""",
    test=r"""
static MinSumSquaredDifference solution;

TEST(examples) {
    expectEqual(579LL, solution.minSumSquareDiff({1, 2, 3, 4}, {2, 10, 20, 19}, 0, 0));
    expectEqual(43LL, solution.minSumSquareDiff({1, 4, 10, 12}, {5, 8, 6, 9}, 1, 1));
    expectEqual(0LL, solution.minSumSquareDiff({1, 2}, {5, 5}, 1000000000, 1000000000));
    expectEqual(9999800001LL, solution.minSumSquareDiff({100000}, {0}, 1, 0));
}
""",
    versions=[
        dict(
            name='Sort and lower in levels',
            idea='Sort the differences and lower the whole group at the top to the next value.',
            approach=r"""
**Water level.** The `w` largest differences have the same height. Lowering all of them to the next value costs `w` times the gap. If the budget is not enough, they end at two neighbouring heights.

* Time: **O(n log n)** — sorting; one step per element afterwards.
* Space: **O(n)** — the differences.
""",
            code=r"""
class MinSumSquaredDifference {
public:
    long long minSumSquareDiff(const std::vector<int>& nums1, const std::vector<int>& nums2, int k1, int k2) {
        int n = std::ssize(nums1);
        std::vector<int> d(n);
        for (int i = 0; i < n; ++i) d[i] = std::abs(nums1[i] - nums2[i]);
        std::sort(d.begin(), d.end());
        long long steps = static_cast<long long>(k1) + k2, sum = 0;
        int i = n - 1;
        long long height = d[i];
        while (height > 0) {
            while (i > 0 && d[i - 1] >= height) --i;
            long long width = n - i, next = i > 0 ? d[i - 1] : 0, cost = width * (height - next);
            if (cost > steps) {
                height -= steps / width;
                long long lower = steps % width;
                sum = lower * (height - 1) * (height - 1) + (width - lower) * height * height;
                break;
            }
            steps -= cost;
            height = next;
        }
        for (int j = 0; j < i && height > 0; ++j) sum += static_cast<long long>(d[j]) * d[j];
        return sum;
    }
};
""",
            tc='nlogn',
            sc='n',
            trace=r"""
function run(a, b, k) {
  const d = a.map((x, i) => Math.abs(x - b[i])).sort((x, y) => x - y), n = d.length; A.step('Sort the differences.', A.arr('difference', d), A.vars({ steps: k })); let i = n - 1, h = d[i]; while (h > 0) { while (i > 0 && d[i - 1] >= h) i--; const w = n - i, x = i ? d[i - 1] : 0, c = w * (h - x), H = Object.fromEntries([...Array(w).keys()].map(j => [i + j, 'ok'])); if (c > k) { const q = Math.floor(k / w), l = k % w; for (let j = i; j < n; j++) d[j] = h - q - (j - i < l ? 1 : 0); A.step(`${k} step${k === 1 ? '' : 's'} for ${w} differences of ${h}: not enough for the level ${x}. ${l} end at ${h - q - 1}, ${w - l} at ${h - q}.`, A.arr('difference', d, { hl: H }), A.vars({ steps: 0 })); break; } k -= c; h = x; for (let j = i; j < n; j++) d[j] = h; A.step(`Lower ${w} difference${w > 1 ? 's' : ''} to ${x} for ${c} step${c === 1 ? '' : 's'}.`, A.arr('difference', d, { hl: H }), A.vars({ steps: k })); } const s = d.reduce((x, y) => x + y * y, 0); A.step(`Sum of squares: ${d.map(x => `${x}²`).join(' + ')}.`, A.arr('difference', d)); A.step(`Result ${s}.`, A.text('Result', s, 'ok'));
}
A.scenario('Many steps', '9 steps', () => run([1, 2, 9, 4], [7, 3, 4, 9], 9));
""",
        ),
        dict(
            name='Lower the largest differences in buckets',
            idea='Both budgets act on the differences; always lower the largest ones, a whole level at a time.',
            approach=r"""
**Only differences count.** One step in either array changes one difference by 1, so there are `k1 + k2` steps. Lowering `d` to `d - 1` saves `2d - 1`: the largest first. Count how many differences have each size. From the top, move as many as the budget allows from size `d` to `d - 1`.

* Time: **O(n + V)** — `V` is the largest difference.
* Space: **O(V)** — the buckets.
""",
            code=r"""
class MinSumSquaredDifference {
public:
    long long minSumSquareDiff(const std::vector<int>& nums1, const std::vector<int>& nums2, int k1, int k2) {
        long long steps = static_cast<long long>(k1) + k2, sum = 0;
        std::vector<long long> count(100'001);
        for (int i = 0; i < std::ssize(nums1); ++i) ++count[std::abs(nums1[i] - nums2[i])];
        for (int d = 100'000; d > 0; --d) {
            long long lowered = std::min(steps, count[d]);
            steps -= lowered;
            count[d - 1] += lowered;
            sum += (count[d] - lowered) * d * d;
        }
        return sum;
    }
};
""",
            trace=r"""
function run(a, b, k) {
  const D = a.map((x, i) => Math.abs(x - b[i])), c = new Array(Math.max(...D) + 1).fill(0); D.forEach(d => c[d]++); A.step('Compute the differences.', A.arr('nums1', a), A.arr('nums2', b), A.arr('difference', D)); A.step(`Count them by size. ${k} step${k === 1 ? '' : 's'} may be used.`, A.arr('how many have each size', c)); let s = 0; for (let d = c.length - 1; d > 0; d--) { if (!c[d]) continue; const l = Math.min(k, c[d]); k -= l; c[d - 1] += l; c[d] -= l; s += c[d] * d * d; A.step(l ? `Lower ${l} difference${l > 1 ? 's' : ''} from ${d} to ${d - 1}.${c[d] ? ` ${c[d]} stay at ${d}.` : ''}` : `No steps are left: ${c[d]} × ${d}² = ${c[d] * d * d}.`, A.arr('how many have each size', c, { hl: { [d]: 'cur', ...(l ? { [d - 1]: 'ok' } : {}) } }), A.vars({ 'steps left': k, sum: s })); } A.step(`Sum of squares: ${s}.`, A.text('Result', s, 'ok'));
}
A.scenario('Two steps', 'k1 = 1, k2 = 1', () => run([1, 4, 10, 12], [5, 8, 6, 9], 2));
A.scenario('Many steps', '9 steps', () => run([1, 2, 9, 4], [7, 3, 4, 9], 9));
""",
        ),
    ],
)
