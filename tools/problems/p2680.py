"""2680. Maximum OR"""

PROBLEM = dict(
    num=2680,
    slug='maximum-or',
    title='Maximum OR',
    diff='Medium',
    topic='Bit Manipulation',
    spec=r"""
In one operation, multiply a number by 2. Return the largest possible OR of all numbers after at most `k` operations.

**Example**
```
[12,9], k = 1  → 30
[8,1,2], k = 2 → 35
```

**Constraints**
* `1 <= n <= 10^5`, `1 <= nums[i] <= 10^9`, `1 <= k <= 15`
""",
    test=r"""
static MaximumOr solution;

TEST(examples) {
    expectEqual(30LL, solution.maximumOr({12, 9}, 1));
    expectEqual(35LL, solution.maximumOr({8, 1, 2}, 2));
    expectEqual(32768000000000LL, solution.maximumOr({1000000000}, 15));
}
""",
    versions=[
        dict(
            name='Prefix and suffix OR',
            idea='Combine everything before and everything behind each number.',
            approach=r"""
**Two directions.** OR has no inverse operation, so the OR of all others is composed of a prefix and a suffix.

* Time: **O(n)** — two passes.
* Space: **O(n)** — the suffix values.
""",
            code=r"""
class MaximumOr {
public:
    long long maximumOr(const std::vector<int>& nums, int k) {
        int n = std::ssize(nums);
        std::vector<int> suffix(n + 1);
        for (int i = n - 1; i >= 0; --i) suffix[i] = suffix[i + 1] | nums[i];
        long long best = 0;
        int prefix = 0;
        for (int i = 0; i < n; ++i) {
            best = std::max(best, prefix | (static_cast<long long>(nums[i]) << k) | suffix[i + 1]);
            prefix |= nums[i];
        }
        return best;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(a, k) {
  const n = a.length, S = new Array(n + 1).fill(0); let p = 0, b = 0; A.step('First the OR from each index to the end.', A.arr('nums', a)); for (let i = n - 1; i >= 0; i--) { S[i] = S[i + 1] | a[i]; A.step(`From index ${i}: ${S[i]}.`, A.arr('nums', a, { range: [i, n - 1] }), A.arr('suffix', S, { hl: { [i]: 'cur' } })); } a.forEach((x, i) => { const v = p | (x << k) | S[i + 1]; b = Math.max(b, v); A.step(`${p} | ${x << k} | ${S[i + 1]} = ${v}.`, A.arr('nums', a, { hl: { [i]: 'cur' } }), A.arr('suffix', S, { hl: { [i + 1]: 'ok' } }), A.vars({ prefix: p, best: b })); p |= x; }); A.step(`Largest OR ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Three numbers', 'k = 2', () => run([8, 1, 2], 2));
""",
        ),
        dict(
            name='Bits that occur more than once',
            idea='Two masks are enough to know the OR of all other numbers.',
            approach=r"""
**All operations on one number.** The highest bit of the result decides, and it gets highest if one number takes all shifts. Try each number. The OR of the others consists of the bits that occur at least twice (`twice`) and the bits of the total OR that are not in this number.

* Time: **O(n)** — two passes.
* Space: **O(1)** — two masks.
""",
            code=r"""
class MaximumOr {
public:
    long long maximumOr(const std::vector<int>& nums, int k) {
        long long all = 0, twice = 0, best = 0;
        for (int x : nums) {
            twice |= all & x;
            all |= x;
        }
        for (long long x : nums) best = std::max(best, twice | (all ^ x) | (x << k));
        return best;
    }
};
""",
            trace=r"""
function run(a, k) {
  const W = (Math.max(...a) << k).toString(2).length, B = x => [...x.toString(2).padStart(W, '0')]; let o = 0, t = 0, b = 0; A.step(`${k} shift${k > 1 ? 's' : ''} to the left, all for one number.`, A.arr('nums', a), A.grid('in binary', a.map(B))); for (const x of a) { t |= o & x; o |= x; } A.step('Which bits occur, and which at least twice?', A.grid('in binary', a.map(B)), A.chars('all', B(o)), A.chars('twice', B(t))); a.forEach((x, i) => { const r = t | (o ^ x), v = r | (x << k); const n = v > b; b = Math.max(b, v); A.step(`Shift ${x} to ${x << k}. The others give ${r}, together ${v}${n ? ', the best so far' : ''}.`, A.arr('nums', a, { hl: { [i]: 'cur' } }), A.grid('shifted, others, OR', [B(x << k), B(r), B(v)], { hl: Object.fromEntries(B(v).flatMap((c, j) => (c === '1' ? [[`2,${j}`, n ? 'ok' : 'sel']] : []))) }), A.vars({ best: b })); }); A.step(`Largest OR ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Smaller number is better', 'k = 1', () => run([12, 9], 1));
A.scenario('Three numbers', 'k = 2', () => run([8, 1, 2], 2));
""",
        ),
    ],
)
