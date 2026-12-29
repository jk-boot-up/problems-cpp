"""1922. Count Good Numbers"""

PROBLEM = dict(
    num=1922,
    slug='count-good-numbers',
    title='Count Good Numbers',
    diff='Medium',
    topic='Math',
    spec=r"""
A digit string is good if the digits at even indices are even (0, 2, 4, 6, 8) and those at odd indices are prime (2, 3, 5, 7). Return how many good strings of length `n` exist, modulo `10^9 + 7`.

**Example**
```
1  → 5
4  → 400
50 → 564908303
```

**Constraints**
* `1 <= n <= 10^15`
""",
    test=r"""
static CountGoodNumbers solution;

TEST(examples) {
    expectEqual(5, solution.countGoodNumbers(1));
    expectEqual(400, solution.countGoodNumbers(4));
    expectEqual(564908303, solution.countGoodNumbers(50));
    expectEqual(2000, solution.countGoodNumbers(5));
}
""",
    versions=[
        dict(
            name='Multiply place by place',
            idea='Go through all places and multiply by 5 or 4.',
            approach=r"""
**Simple loop.** Correct, but hopeless for lengths like 10^15.

* Time: **O(n)** — one multiplication per place.
* Space: **O(1)**
""",
            code=r"""
class CountGoodNumbers {
public:
    int countGoodNumbers(long long n) {
        long long result = 1;
        for (long long i = 0; i < n; ++i) result = result * (i % 2 == 0 ? 5 : 4) % 1'000'000'007;
        return static_cast<int>(result);
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(n) {
  let r = 1; const C = [...Array(n).keys()].map(i => (i % 2 ? 4 : 5)); A.step('5 even digits for even places, 4 primes for odd places.', A.arr('choices per place', C)); C.forEach((c, i) => { r *= c; A.step(`Place ${i}: times ${c} makes ${r}.`, A.arr('choices per place', C, { hl: { [i]: 'cur' } }), A.vars({ result: r })); }); A.step(`${r} good strings.`, A.text('Result', r, 'ok'));
}
A.scenario('Odd length', 'n = 5', () => run(5));
""",
        ),
        dict(
            name='Fast exponentiation',
            idea='Multiply 5 choices for even places and 4 for odd places, with powers by squaring.',
            approach=r"""
**5^⌈n/2⌉ · 4^⌊n/2⌋.** The places are independent. Two neighbouring places have 20 choices, so compute `20^(n / 2)` and multiply by 5 for an odd length. Squaring the base while halving the exponent needs about 50 steps for the largest `n`.

* Time: **O(log n)** — one step per bit of the exponent.
* Space: **O(1)**
""",
            code=r"""
class CountGoodNumbers {
public:
    int countGoodNumbers(long long n) {
        long long mod = 1'000'000'007, result = n % 2 == 0 ? 1 : 5, base = 20;
        for (long long e = n / 2; e > 0; e /= 2) {
            if (e % 2 == 1) result = result * base % mod;
            base = base * base % mod;
        }
        return static_cast<int>(result);
    }
};
""",
            trace=r"""
function run(n) {
  const M = 1000000007n; let r = n % 2 ? 5n : 1n, b = 20n, e = Math.floor(n / 2); A.step(`Length ${n}: ${e} pair${e === 1 ? '' : 's'} with 5 × 4 = 20 choices${n % 2 ? ' and one single even place with 5' : ''}.`, A.arr('choices per place', [...Array(Math.min(n, 14)).keys()].map(i => (i % 2 ? 4 : 5)))); A.step(`Compute 20^${e}. In binary, ${e} is ${e.toString(2)}.`, A.vars({ result: String(r), base: String(b), exponent: e })); while (e) { const o = e % 2; if (o) r = r * b % M; b = b * b % M; e = Math.floor(e / 2); A.step(`${o ? 'The last bit is 1: multiply the result. ' : 'The last bit is 0. '}Then square the base.`, A.vars({ result: String(r), base: String(b), exponent: e })); } A.step(`${r} good strings (modulo 10⁹ + 7).`, A.text('Result', String(r), 'ok'));
}
A.scenario('Odd length', 'n = 5', () => run(5));
A.scenario('Longer string', 'n = 50', () => run(50));
""",
        ),
    ],
)
