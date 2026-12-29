"""1005. Maximize Sum Of Array After K Negations"""

PROBLEM = dict(
    num=1005,
    slug='maximize-sum-of-array-after-k-negations',
    title='Maximize Sum Of Array After K Negations',
    diff='Easy',
    topic='Greedy',
    spec=r"""
Choose an element and negate it, exactly `k` times (the same one may be chosen repeatedly). Return the largest possible sum.

**Example**
```
[4,2,3], k = 1       → 5
[3,-1,0,2], k = 3    → 6
[2,-3,-1,5,-4], k = 2 → 13
```

**Constraints**
* `1 <= nums.length <= 10^4`, `-100 <= nums[i] <= 100`
""",
    test=r"""
static SumAfterNegations solution;

TEST(examples) {
    expectEqual(5, solution.largestSumAfterKNegations({4, 2, 3}, 1));
    expectEqual(6, solution.largestSumAfterKNegations({3, -1, 0, 2}, 3));
    expectEqual(13, solution.largestSumAfterKNegations({2, -3, -1, 5, -4}, 2));
    expectEqual(3, solution.largestSumAfterKNegations({-2, -3, 2}, 3));
}
""",
    versions=[
        dict(
            name='Sort and flip',
            idea='Sort the array and flip from the left while the numbers are negative.',
            approach=r"""
**Direct version.** Flip the first `k` negative numbers. If an odd number of flips remains, subtract twice the smallest absolute value.

* Time: **O(n log n)** — sorting.
* Space: **O(n)** — the copy.
""",
            code=r"""
class SumAfterNegations {
public:
    int largestSumAfterKNegations(const std::vector<int>& nums, int k) {
        std::vector<int> a = nums;
        std::sort(a.begin(), a.end());
        for (int i = 0; i < std::ssize(a) && k > 0 && a[i] < 0; ++i, --k) a[i] = -a[i];
        int sum = 0, smallest = INT_MAX;
        for (int x : a) {
            sum += x;
            smallest = std::min(smallest, x < 0 ? -x : x);
        }
        return k % 2 == 0 ? sum : sum - 2 * smallest;
    }
};
""",
            tc='nlogn',
            sc='n',
            trace=r"""
function run(a, k) {
  a = a.slice().sort((x, y) => x - y); A.step('Sort the numbers.', A.arr('nums', a), A.vars({ k })); const h = {}; for (let i = 0; i < a.length && k && a[i] < 0; i++) { a[i] = -a[i]; k--; h[i] = 'ok'; A.step(`Flip ${-a[i]} to ${a[i]}.`, A.arr('nums', a, { hl: h }), A.vars({ k })); } let s = a.reduce((x, y) => x + y); A.step(`Sum ${s}.`, A.arr('nums', a), A.vars({ k })); if (k % 2) { const m = Math.min(...a.map(Math.abs)); s -= 2 * m; A.step(`An odd number of flips is left: negate the smallest, ${m}.`, A.arr('nums', a, { hl: { [a.findIndex(x => Math.abs(x) === m)]: 'bad' } })); } A.step(`Largest sum: ${s}.`, A.text('Result', s, 'ok'));
}
A.scenario('Flips are left', '5 flips', () => run([4, -2, 3, -5, 1], 5));
""",
        ),
        dict(
            name='Counting sort by value',
            idea='Flip the smallest negative numbers first; a remaining odd flip costs the smallest absolute value.',
            approach=r"""
**Buckets for values.** Go through the values from -100 to -1 and flip as many copies as `k` allows. If flips are left, all numbers are non-negative now: an even number of flips cancels out; an odd one makes the smallest number negative, which lowers the sum by twice its value.

* Time: **O(n)** — plus 201 buckets.
* Space: **O(1)** — 201 counters.
""",
            code=r"""
class SumAfterNegations {
public:
    int largestSumAfterKNegations(const std::vector<int>& nums, int k) {
        std::vector<int> count(201);
        int sum = 0, smallest = 100;
        for (int x : nums) {
            ++count[x + 100];
            sum += x;
            smallest = std::min(smallest, std::abs(x));
        }
        for (int x = -100; x < 0 && k > 0; ++x) {
            int flips = std::min(k, count[x + 100]);
            sum -= 2 * x * flips;
            k -= flips;
        }
        return k % 2 == 0 ? sum : sum - 2 * smallest;
    }
};
""",
            trace=r"""
function run(a, k) {
  const c = {}; a.slice().sort((x, y) => x - y).forEach(x => (c[x] = (c[x] || 0) + 1)); const K = [...new Set(a)].sort((x, y) => x - y), M = () => A.arr('value × count, in order', K.map(x => `${x} × ${c[x]}`), { noIdx: true }); let s = a.reduce((x, y) => x + y); const m = Math.min(...a.map(Math.abs)); A.step('Count the values and compute the sum.', A.arr('nums', a), M(), A.vars({ sum: s, k, 'smallest absolute value': m })); K.forEach((x, i) => { if (x >= 0 || !k) return; const f = Math.min(k, c[x]); s -= 2 * x * f; k -= f; A.step(`Flip ${f === 1 ? '' : `${f} times `}${x} to ${-x}: the sum rises by ${-2 * x * f}.`, A.arr('value × count, in order', K.map(y => `${y} × ${c[y]}`), { noIdx: true, hl: { [i]: 'ok' } }), A.vars({ sum: s, k })); }); if (k % 2) { s -= 2 * m; A.step(`${k} flip${k > 1 ? 's' : ''} left, an odd number: the smallest value ${m} becomes negative.`, A.vars({ sum: s, k: 0 })); } else A.step(k ? `${k} flips left: an even number cancels out.` : 'No flips are left.', A.vars({ sum: s })); A.step(`Largest sum: ${s}.`, A.text('Result', s, 'ok'));
}
A.scenario('Two negative numbers', 'k = 2', () => run([2, -3, -1, 5, -4], 2));
A.scenario('Flips are left', 'k = 5', () => run([4, -2, 3, -5, 1], 5));
""",
        ),
    ],
)
