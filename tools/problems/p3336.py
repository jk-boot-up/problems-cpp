"""3336. Find the Number of Subsequences With Equal GCD"""

PROBLEM = dict(
    num=3336,
    slug='find-the-number-of-subsequences-with-equal-gcd',
    title='Find the Number of Subsequences With Equal GCD',
    diff='Hard',
    topic='Multidimensional DP',
    spec=r"""
Count the pairs of non-empty subsequences of `nums` that have no index in common and the same greatest common divisor, modulo `10^9 + 7`. The order of the two matters.

**Example**
```
[1,2,3,4]  → 10
[10,20,30] → 2
[1,1,1,1]  → 50
```

**Constraints**
* `1 <= nums.length, nums[i] <= 200`
""",
    test=r"""
static EqualGcdSubsequences solution;

TEST(examples) {
    expectEqual(10, solution.subsequencePairCount({1, 2, 3, 4}));
    expectEqual(2, solution.subsequencePairCount({10, 20, 30}));
    expectEqual(50, solution.subsequencePairCount({1, 1, 1, 1}));
    expectEqual(0, solution.subsequencePairCount({7}));
}
""",
    versions=[
        dict(
            name='Try all assignments',
            idea='Put each number into the first, the second or no subsequence.',
            approach=r"""
**Recursion.** Carry both divisors along and compare them at the end. Every combination is visited separately.

* Time: **O(3^n)** — three choices per number.
* Space: **O(n)** — recursion depth.
""",
            code=r"""
class EqualGcdSubsequences {
public:
    int subsequencePairCount(const std::vector<int>& nums) {
        return static_cast<int>(count(nums, 0, 0, 0) % 1'000'000'007);
    }

private:
    long long count(const std::vector<int>& nums, int i, int a, int b) {
        if (i == std::ssize(nums)) return a == b && a > 0 ? 1 : 0;
        return count(nums, i + 1, a, b) + count(nums, i + 1, gcd(a, nums[i]), b) +
               count(nums, i + 1, a, gcd(b, nums[i]));
    }

    int gcd(int a, int b) { return b == 0 ? a : gcd(b, a % b); }
};
""",
            tc='exp',
            sc='n',
            trace=r"""
function run(a) {
  const G = (x, y) => (y ? G(y, x % y) : x), S = []; let t = 0; A.step('Assign each number: 1 for the first, 2 for the second, – for none.', A.arr('nums', a)); (function f(i, p, q) { if (i === a.length) { const o = p === q && p > 0; if (o) t++; A.step(`${o ? `Both divisors are ${p}` : !p || !q ? 'One subsequence is empty' : `Divisors ${p} and ${q}`}.`, A.arr('nums', a), A.arr('assignment', S, { noIdx: true, hl: Object.fromEntries(S.map((x, k) => [k, x === '–' ? '' : o ? 'ok' : x === 1 ? 'cur' : 'alt'])) }), A.vars({ pairs: t })); return; } S.push('–'); f(i + 1, p, q); S.pop(); S.push(1); f(i + 1, G(p, a[i]), q); S.pop(); S.push(2); f(i + 1, p, G(q, a[i])); S.pop(); })(0, 0, 0); A.step(`${t} pairs.`, A.text('Result', t, 'ok'));
}
A.scenario('Multiples of ten', '[10,20,30]', () => run([10, 20, 30]));
""",
        ),
        dict(
            name='DP over both divisors',
            idea='Each number goes to the first, the second or neither subsequence; only both greatest common divisors matter.',
            approach=r"""
**State = two divisors.** `ways[a][b]` counts the assignments so far with the divisors `a` and `b`; 0 stands for an empty subsequence, since `gcd(0, x) = x`. For every number, each state goes on in three ways: skip, `gcd(a, x)`, or `gcd(b, x)`. At the end, add `ways[g][g]` for all `g > 0`. A precomputed gcd table saves time.

* Time: **O(n · V²)** — `V` is the largest number.
* Space: **O(V²)** — two tables.
""",
            code=r"""
class EqualGcdSubsequences {
public:
    int subsequencePairCount(const std::vector<int>& nums) {
        int mod = 1'000'000'007, max = 0;
        for (int x : nums) max = std::max(max, x);
        std::vector<std::vector<int>> ways(max + 1, std::vector<int>(max + 1));
        ways[0][0] = 1;
        for (int x : nums) {
            std::vector<int> g(max + 1);
            for (int a = 0; a <= max; ++a) g[a] = gcd(a, x);
            std::vector<std::vector<int>> next(max + 1);
            for (int a = 0; a <= max; ++a) next[a] = ways[a];
            for (int a = 0; a <= max; ++a) {
                for (int b = 0; b <= max; ++b) {
                    int w = ways[a][b];
                    if (w == 0) continue;
                    next[g[a]][b] = (next[g[a]][b] + w) % mod;
                    next[a][g[b]] = (next[a][g[b]] + w) % mod;
                }
            }
            ways = std::move(next);
        }
        long long total = 0;
        for (int d = 1; d <= max; ++d) total += ways[d][d];
        return static_cast<int>(total % mod);
    }

private:
    int gcd(int a, int b) { return b == 0 ? a : gcd(b, a % b); }
};
""",
            trace=r"""
function run(a) {
  const G = (x, y) => (y ? G(y, x % y) : x); let W = { '0, 0': 1 }; const S = () => Object.fromEntries(Object.entries(W).sort((p, q) => p[0].localeCompare(q[0], 'en', { numeric: true }))); A.step('State: divisor of the first and of the second subsequence. 0 means empty.', A.arr('nums', a), A.map('ways', S())); a.forEach((x, i) => { const N = { ...W }; for (const [k, w] of Object.entries(W)) { const [p, q] = k.split(', ').map(Number); for (const t of [`${G(p, x)}, ${q}`, `${p}, ${G(q, x)}`]) N[t] = (N[t] || 0) + w; } W = N; A.step(`Number ${x}: skip it, or put it into the first or second one. ${Object.keys(W).length} states.`, A.arr('nums', a, { hl: { [i]: 'cur' } }), A.map('ways', S())); }); const E = Object.entries(W).filter(([k]) => { const [p, q] = k.split(', '); return p === q && p !== '0'; }); let t = 0; E.forEach(([k, w]) => { t += w; A.step(`Equal divisors ${k.split(', ')[0]}: ${w} way${w === 1 ? '' : 's'}.`, A.map('ways', S(), { hl: k }), A.vars({ total: t })); }); if (!E.length) A.step('No state has equal divisors.', A.map('ways', S())); A.step(`${t} pairs.`, A.text('Result', t, 'ok'));
}
A.scenario('Multiples of ten', '[10,20,30]', () => run([10, 20, 30]));
A.scenario('One to four', '[1,2,3,4]', () => run([1, 2, 3, 4]));
""",
        ),
    ],
)
