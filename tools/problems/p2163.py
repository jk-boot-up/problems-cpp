"""2163. Minimum Difference in Sums After Removal of Elements"""

PROBLEM = dict(
    num=2163,
    slug='minimum-difference-in-sums-after-removal-of-elements',
    title='Minimum Difference in Sums After Removal of Elements',
    diff='Hard',
    topic='Heap',
    spec=r"""
`nums` has `3n` elements. Remove `n` of them; of the rest (in order), the first `n` form the first part and the others the second. Return the smallest possible `sum(first) - sum(second)`.

**Example**
```
[3,1,2]       → -1
[7,9,5,8,1,3] → 1
```

**Constraints**
* `1 <= n <= 10^5`
""",
    test=r"""
static MinimumDifferenceAfterRemoval solution;

TEST(examples) {
    expectEqual(-1LL, solution.minimumDifference({3, 1, 2}));
    expectEqual(1LL, solution.minimumDifference({7, 9, 5, 8, 1, 3}));
    expectEqual(-18LL, solution.minimumDifference({1, 2, 3, 4, 5, 6, 7, 8, 9}));
}
""",
    versions=[
        dict(
            name='Sort both sides for each border',
            idea='Try every border and sort the numbers on both sides.',
            approach=r"""
**Direct solution.** For a border, sort copies of the two sides and add up the `n` smallest and the `n` largest numbers.

* Time: **O(n² log n)** — sorting for `n + 1` borders.
* Space: **O(n)** — the copies.
""",
            code=r"""
class MinimumDifferenceAfterRemoval {
public:
    long long minimumDifference(const std::vector<int>& nums) {
        int n = std::ssize(nums) / 3;
        long long best = LLONG_MAX;
        for (int border = n; border <= 2 * n; ++border) {
            std::vector<int> left = std::vector<int>(nums.begin(), nums.begin() + border);
            std::vector<int> right = std::vector<int>(nums.begin() + border, nums.begin() + 3 * n);
            std::sort(left.begin(), left.end());
            std::sort(right.begin(), right.end());
            long long difference = 0;
            for (int i = 0; i < n; ++i) difference += left[i] - right[std::ssize(right) - 1 - i];
            best = std::min(best, difference);
        }
        return best;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(a) {
  const n = a.length / 3, U = x => x.slice().sort((p, q) => p - q), sum = x => x.reduce((p, q) => p + q, 0); let b = Infinity; A.step('Try every border.', A.arr('nums', a)); for (let k = n; k <= 2 * n; k++) { const l = U(a.slice(0, k)), r = U(a.slice(k)), x = sum(l.slice(0, n)), y = sum(r.slice(-n)); b = Math.min(b, x - y); A.step(`Border ${k}: ${x} − ${y} = ${x - y}.`, A.arr('left, sorted', l, { noIdx: true, hl: Object.fromEntries([...Array(n).keys()].map(i => [i, 'ok'])) }), A.arr('right, sorted', r, { noIdx: true, hl: Object.fromEntries([...Array(n).keys()].map(i => [r.length - 1 - i, 'alt'])) }), A.vars({ best: b })); } A.step(`Smallest difference: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Six numbers', 'n = 2', () => run([7, 9, 5, 8, 1, 3]));
""",
        ),
        dict(
            name='Two heaps from both ends',
            idea='For each border, take the n smallest numbers on the left and the n largest on the right.',
            approach=r"""
**Choose a border.** The first part lies left of some border between index `n` and `2n`, the second one right of it. A max-heap run from the left keeps the `n` smallest numbers and their sum for every border. A min-heap run from the right keeps the `n` largest. Combine both sums at each border.

* Time: **O(n log n)** — two runs with heap operations.
* Space: **O(n)** — heaps and sums.
""",
            code=r"""
class MinimumDifferenceAfterRemoval {
public:
    long long minimumDifference(const std::vector<int>& nums) {
        int n = std::ssize(nums) / 3;
        std::vector<long long> left(n + 1);  // left[i]: sum of the smallest n of the first n + i numbers
        std::priority_queue<int> smallest;   // the n smallest so far, largest on top
        long long sum = 0;
        for (int i = 0; i < 2 * n; ++i) {
            smallest.push(nums[i]);
            sum += nums[i];
            if (i >= n) {
                sum -= smallest.top();
                smallest.pop();
            }
            if (i >= n - 1) left[i - n + 1] = sum;
        }
        std::priority_queue<int, std::vector<int>, std::greater<>> largest;  // the n largest so far, smallest on top
        sum = 0;
        long long best = LLONG_MAX;
        for (int i = 3 * n - 1; i >= n; --i) {
            largest.push(nums[i]);
            sum += nums[i];
            if (i < 2 * n) {
                sum -= largest.top();
                largest.pop();
            }
            if (i <= 2 * n) best = std::min(best, left[i - n] - sum);
        }
        return best;
    }
};
""",
            trace=r"""
function run(a) {
  const n = a.length / 3, S = [], S2 = {}; let h = []; const sum = x => x.reduce((p, q) => p + q, 0); A.step(`Remove ${n} of ${3 * n} numbers. The border lies between ${n} and ${2 * n}.`, A.arr('nums', a)); for (let i = 0; i < 2 * n; i++) { h.push(a[i]); h.sort((x, y) => y - x); const d = h.length > n ? h.shift() : null; if (h.length === n) { S.push(sum(h)); A.step(`Left of border ${i + 1}: ${d !== null ? `drop ${d}, ` : ''}the ${n} smallest sum to ${S.at(-1)}.`, A.arr('nums', a, { range: [0, i], hl: { [i]: 'cur' } }), A.arr('smallest', h, { noIdx: true })); } } h = []; let b = Infinity; for (let i = 3 * n - 1; i >= n; i--) { h.push(a[i]); h.sort((x, y) => x - y); const d = h.length > n ? h.shift() : null; if (h.length === n) { const s = sum(h), l = S[i - n]; b = Math.min(b, l - s); A.step(`Right of border ${i}: ${d !== null ? `drop ${d}, ` : ''}the ${n} largest sum to ${s}. Difference ${l} − ${s} = ${l - s}.`, A.arr('nums', a, { range: [i, 3 * n - 1], hl: { [i]: 'alt' } }), A.arr('largest', h, { noIdx: true }), A.vars({ best: b })); } } A.step(`Smallest difference: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Six numbers', 'n = 2', () => run([7, 9, 5, 8, 1, 3]));
A.scenario('Nine numbers', 'n = 3', () => run([4, 1, 9, 6, 2, 8, 3, 7, 5]));
""",
        ),
    ],
)
