"""1390. Four Divisors"""

PROBLEM = dict(
    num=1390,
    slug='four-divisors',
    title='Four Divisors',
    diff='Medium',
    topic='Number Theory',
    spec=r"""
Return the sum of all divisors of those numbers in `nums` that have exactly four divisors.

**Example**
```
[21,4,7]    → 32   (1 + 3 + 7 + 21)
[21,21]     → 64
[1,2,3,4,5] → 0
```

**Constraints**
* `1 <= nums.length <= 10^4`, `1 <= nums[i] <= 10^5`
""",
    test=r"""
static FourDivisors solution;

TEST(examples) {
    expectEqual(32, solution.sumFourDivisors({21, 4, 7}));
    expectEqual(64, solution.sumFourDivisors({21, 21}));
    expectEqual(0, solution.sumFourDivisors({1, 2, 3, 4, 5}));
    expectEqual(33, solution.sumFourDivisors({8, 10, 16}));
}
""",
    versions=[
        dict(
            name='Trial division',
            idea='Find the divisor pairs of each number up to its square root.',
            approach=r"""
**Pairs of divisors.** Besides 1 and the number itself, there must be exactly one more pair `d · e` with `d ≠ e`. Stop when a second one appears.

* Time: **O(n · √V)** — up to 316 divisions per number.
* Space: **O(1)**
""",
            code=r"""
class FourDivisors {
public:
    int sumFourDivisors(const std::vector<int>& nums) {
        int total = 0;
        for (int x : nums) {
            int pairs = 0, sum = 1 + x;
            for (int d = 2; d * d <= x && pairs < 2; ++d) {
                if (x % d != 0) continue;
                pairs += d * d == x ? 2 : 1;  // a square root would give an odd number of divisors
                sum += d + x / d;
            }
            if (pairs == 1) total += sum;
        }
        return total;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(a) {
  let t = 0; A.step('Look for divisor pairs of each number.', A.arr('nums', a)); a.forEach((x, i) => { const P = []; for (let d = 1; d * d <= x; d++) if (x % d === 0) P.push(d * d === x ? `${d} × ${d}` : `${d} × ${x / d}`); const n = P.length * 2 - (Number.isInteger(Math.sqrt(x)) ? 1 : 0), D = [...Array(x).keys()].map(k => k + 1).filter(k => x % k === 0), o = n === 4; if (o) t += D.reduce((p, q) => p + q); A.step(`${x} has ${n} divisor${n === 1 ? '' : 's'}${o ? `: ${D.join(' + ')} = ${D.reduce((p, q) => p + q)}` : ''}.`, A.arr('nums', a, { hl: { [i]: o ? 'ok' : 'bad' } }), A.arr('pairs', P, { noIdx: true }), A.vars({ total: t })); }); A.step(`Total ${t}.`, A.text('Result', t, 'ok'));
}
A.scenario('Different numbers', '[21,4,7,8,12]', () => run([21, 4, 7, 8, 12]));
""",
        ),
        dict(
            name='Sieve of divisor sums',
            idea='Add every d to the count and sum of all its multiples; then look up each number.',
            approach=r"""
**Harmonic sum.** For `d = 1 … V`, visit `d, 2d, 3d, …`. This takes `V/1 + V/2 + … ≈ V ln V` steps. Afterwards, the number of divisors and their sum are known for every number.

* Time: **O(V log V + n)** — `V` is the largest number.
* Space: **O(V)** — two arrays.
""",
            code=r"""
class FourDivisors {
public:
    int sumFourDivisors(const std::vector<int>& nums) {
        int max = 0;
        for (int x : nums) max = std::max(max, x);
        std::vector<int> count(max + 1);
        std::vector<int> sum(max + 1);
        for (int d = 1; d <= max; ++d) {
            for (int m = d; m <= max; m += d) {
                ++count[m];
                sum[m] += d;
            }
        }
        int total = 0;
        for (int x : nums)
            if (count[x] == 4) total += sum[x];
        return total;
    }
};
""",
            trace=r"""
function run(a) {
  const V = Math.max(...a), c = new Array(V + 1).fill(0), s = c.slice(); c[0] = s[0] = ''; A.step(`Count divisors for all numbers up to ${V}.`, A.arr('nums', a), A.arr('divisor count', c)); for (let d = 1; d <= V; d++) { const h = {}; for (let m = d; m <= V; m += d) { c[m]++; s[m] += d; h[m] = 'ok'; } if (d <= V / 2 || d === V) A.step(d > V / 2 ? `The remaining divisors only reach themselves.` : `Divisor ${d}: visit its ${Object.keys(h).length} multiples.`, A.arr('divisor count', c, { hl: h }), A.arr('divisor sum', s, { hl: h })); } let t = 0; a.forEach((x, i) => { const o = c[x] === 4; if (o) t += s[x]; A.step(`${x} has ${c[x]} divisor${c[x] === 1 ? '' : 's'}${o ? `: add ${s[x]}` : ''}.`, A.arr('nums', a, { hl: { [i]: o ? 'ok' : 'bad' } }), A.arr('divisor count', c, { hl: { [x]: 'cur' } }), A.vars({ total: t })); }); A.step(`Total ${t}.`, A.text('Result', t, 'ok'));
}
A.scenario('Two hits', '[8,10,9,7]', () => run([8, 10, 9, 7]));
A.scenario('One hit', '[15,12,4]', () => run([15, 12, 4]));
""",
        ),
    ],
)
