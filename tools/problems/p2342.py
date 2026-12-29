"""2342. Max Sum of a Pair With Equal Sum of Digits"""

PROBLEM = dict(
    num=2342,
    slug='max-sum-of-a-pair-with-equal-sum-of-digits',
    title='Max Sum of a Pair With Equal Sum of Digits',
    diff='Medium',
    topic='Hash Map',
    spec=r"""
Return the largest `nums[i] + nums[j]` with `i != j` for two numbers with equal digit sums, or `-1`.

**Example**
```
[18,43,36,13,7] → 54   (18 + 36, digit sum 9)
[10,12,19,14]   → -1
```

**Constraints**
* up to `10^5` numbers up to `10^9`
""",
    test=r"""
static EqualDigitSum solution;

TEST(examples) {
    expectEqual(54, solution.maximumSum({18, 43, 36, 13, 7}));
    expectEqual(-1, solution.maximumSum({10, 12, 19, 14}));
    expectEqual(1999999998, solution.maximumSum({999999999, 999999999}));
}
""",
    versions=[
        dict(
            name='Compare all pairs',
            idea='Compute all digit sums, then test every pair.',
            approach=r"""
**Brute force.** The digit sums are computed once in advance.

* Time: **O(n²)** — all pairs.
* Space: **O(n)** — the digit sums.
""",
            code=r"""
class EqualDigitSum {
public:
    int maximumSum(const std::vector<int>& nums) {
        int n = std::ssize(nums), best = -1;
        std::vector<int> sum(n);
        for (int i = 0; i < n; ++i) {
            for (int rest = nums[i]; rest > 0; rest /= 10) sum[i] += rest % 10;
            for (int j = 0; j < i; ++j)
                if (sum[i] == sum[j]) best = std::max(best, nums[i] + nums[j]);
        }
        return best;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(a) {
  const S = a.map(x => [...String(x)].reduce((p, c) => p + +c, 0)); let b = -1; A.step('Digit sums of all numbers.', A.arr('nums', a), A.arr('digit sum', S)); for (let i = 1; i < a.length; i++) for (let j = 0; j < i; j++) { const o = S[i] === S[j]; if (o) b = Math.max(b, a[i] + a[j]); A.step(`${a[j]} and ${a[i]}: ${o ? `equal, together ${a[i] + a[j]}` : 'different digit sums'}.`, A.arr('nums', a, { hl: { [i]: o ? 'ok' : 'cur', [j]: o ? 'ok' : 'cur' } }), A.arr('digit sum', S, { hl: { [i]: o ? 'ok' : 'bad', [j]: o ? 'ok' : 'bad' } }), A.vars({ best: b })); } A.step(b < 0 ? 'No two numbers fit.' : `Largest sum ${b}.`, A.text('Result', b, b < 0 ? 'bad' : 'ok'));
}
A.scenario('Two pairs', '[18,43,36,13,7]', () => run([18, 43, 36, 13, 7]));
""",
        ),
        dict(
            name='Largest number per digit sum',
            idea='For each digit sum, only the largest number so far is a useful partner.',
            approach=r"""
**Small table.** Digit sums are at most 81 (`999999999`), so an array with 82 entries replaces a map. For each number, combine it with the stored one, then keep the larger of both.

* Time: **O(n · d)** — `d` is the number of digits, at most ten.
* Space: **O(1)** — 82 entries.
""",
            code=r"""
class EqualDigitSum {
public:
    int maximumSum(const std::vector<int>& nums) {
        std::vector<int> largest(82);
        int best = -1;
        for (int x : nums) {
            int sum = 0;
            for (int rest = x; rest > 0; rest /= 10) sum += rest % 10;
            if (largest[sum] > 0) best = std::max(best, largest[sum] + x);
            largest[sum] = std::max(largest[sum], x);
        }
        return best;
    }
};
""",
            trace=r"""
function run(a) {
  const L = {}; let b = -1; A.step('Store the largest number for each digit sum.', A.arr('nums', a)); a.forEach((x, i) => { const s = [...String(x)].reduce((p, c) => p + +c, 0), o = L[s]; if (o) b = Math.max(b, o + x); L[s] = Math.max(o || 0, x); A.step(`${x} has the digit sum ${s}: ${o ? `${o} + ${x} = ${o + x}` : 'no partner yet'}.`, A.arr('nums', a, { hl: { [i]: 'cur', [o ? a.indexOf(o) : -1]: 'ok' } }), A.map('largest by digit sum', L, { hl: s }), A.vars({ best: b })); }); A.step(b < 0 ? 'No two numbers fit.' : `Largest sum ${b}.`, A.text('Result', b, b < 0 ? 'bad' : 'ok'));
}
A.scenario('Two pairs', '[18,43,36,13,7]', () => run([18, 43, 36, 13, 7]));
A.scenario('No pair', '[10,12,19,14]', () => run([10, 12, 19, 14]));
""",
        ),
    ],
)
