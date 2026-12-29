"""172. Factorial Trailing Zeroes"""

PROBLEM = dict(
    num=172,
    slug='factorial-trailing-zeroes',
    title='Factorial Trailing Zeroes',
    diff='Medium',
    topic='Math',
    spec=r"""
Return the number of trailing zeroes in `n!`.

**Example**
```
3 → 0 (6),   5 → 1 (120),   0 → 0,   25 → 6
```

**Constraints**
* `0 <= n <= 10^4`

**Follow-up:** logarithmic time.
""",
    test=r"""
static FactorialTrailingZeroes solution;

static void counts(int n, int expected) { expectEqual(expected, solution.trailingZeroes(n)); }

TEST(countsTable) {
    counts(3, 0);
    counts(5, 1);
    counts(0, 0);
    counts(25, 6);
    counts(100, 24);
    counts(10000, 2499);
}
""",
    versions=[
        dict(
            name='Count the fives of each number',
            idea='Look at every fifth number and count how often 5 divides it.',
            approach=r"""
**Follow the definition.** Each zero at the end needs a factor 10 = 2 · 5. There are always enough twos, so only the fives count. 25 contains two of them, 125 three.

* Time: **O(n)** — `n / 5` numbers; the inner loop runs 1.25 times on average.
* Space: **O(1)**
""",
            code=r"""
class FactorialTrailingZeroes {
public:
    int trailingZeroes(int n) {
        int fives = 0;
        for (int i = 5; i <= n; i += 5)
            for (int x = i; x % 5 == 0; x /= 5) ++fives;
        return fives;
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(n) {
  const M = [], F = []; let t = 0; A.step(`Go through the multiples of 5 up to ${n}.`, A.vars({ n, fives: 0 })); for (let i = 5; i <= n; i += 5) { let c = 0, x = i; while (x % 5 === 0) { x /= 5; c++; } t += c; M.push(i); F.push(c); A.step(`${i} contains ${c === 1 ? 'one five' : `${c} fives`}.`, A.arr('number', M, { noIdx: true, hl: { [M.length - 1]: 'cur' } }), A.arr('fives', F, { noIdx: true, hl: { [M.length - 1]: c > 1 ? 'ok' : 'cur' } }), A.vars({ fives: t })); } A.step(`${n}! ends with ${t} zero${t === 1 ? '' : 's'}.`, A.text('Result', t, 'ok'));
}
A.scenario('Up to 30', 'n = 30', () => run(30));
A.scenario('Up to 12', 'n = 12', () => run(12));
""",
        ),
        dict(
            name='Count factors of five',
            idea='Each trailing zero needs a factor 10 = 2 × 5, and 5s are the scarce factor, so count the 5s in n!.',
            approach=r"""
**Legendre's formula for 5.** Multiples of 5 contribute one factor of 5, multiples of 25 another, multiples of 125 another, and so on:
the answer is `n/5 + n/25 + n/125 + …`, computed by repeatedly dividing by 5.

* Time: **O(log n)** — about log₅ n divisions.
* Space: **O(1)** — a counter.
""",
            code=r"""
class FactorialTrailingZeroes {
public:
    int trailingZeroes(int n) {
        int count = 0;
        while (n > 0) {
            n /= 5;
            count += n;
        }
        return count;
    }
};
""",
            trace=r"""
function run(n) {
  const nums = [...Array(n)].map((_, i) => i + 1);
  const fives = k => { let c = 0; while (k % 5 === 0) { c++; k /= 5; } return c; };
  A.step(`${n}! = 1 × 2 × … × ${n}. A trailing zero needs a factor 2 × 5; factors of 2 are plentiful, so count the 5s.`, A.arr('factors', nums, { noIdx: true, hl: Object.fromEntries(nums.map((v, i) => [i, fives(v) ? (fives(v) > 1 ? 'alt' : 'sel') : 'dim'])) }));
  let count = 0, m = n, p = 5;
  while (m > 0) { m = Math.floor(m / 5); count += m; A.step(`${n} ÷ ${p} = ${m} number${m === 1 ? '' : 's'} contribute a factor of 5 at this level. Total: ${count}.`, A.arr('factors', nums, { noIdx: true, hl: Object.fromEntries(nums.map((v, i) => [i, v % p === 0 ? 'ok' : 'dim'])) }), A.vars({ count })); p *= 5; }
  A.step(`${n}! ends with ${count} zero${count === 1 ? '' : 's'}.`, A.text('Result', count, 'ok'));
}
A.scenario('n = 25', '25 contributes two fives', () => run(25));
""",
        ),
    ],
)
