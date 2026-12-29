"""633. Sum of Square Numbers"""

PROBLEM = dict(
    num=633,
    slug='sum-of-square-numbers',
    title='Sum of Square Numbers',
    diff='Medium',
    topic='Two Pointers',
    spec=r"""
Return whether there are integers `a` and `b` with `a² + b² = c`.

**Example**
```
5 → true   (1 + 4)
3 → false
```

**Constraints**
* `0 <= c <= 2^31 - 1`
""",
    test=r"""
static SumOfSquareNumbers solution;

TEST(examples) {
    expectTrue(solution.judgeSquareSum(5));
    expectFalse(solution.judgeSquareSum(3));
    expectTrue(solution.judgeSquareSum(0));
    expectTrue(solution.judgeSquareSum(4));
    expectTrue(solution.judgeSquareSum(2147483600));
    expectFalse(solution.judgeSquareSum(2147483647));
}
""",
    versions=[
        dict(
            name='Check the prime factors',
            idea="By Fermat's theorem, primes of the form 4k + 3 must occur an even number of times.",
            approach=r"""
**Number theory.** A number is a sum of two squares exactly if in its factorization every prime `p ≡ 3 (mod 4)` has an even exponent. Divide out the factors up to the square root; the rest is 1 or a prime.

* Time: **O(√c)** — trial division, often much shorter because `c` shrinks.
* Space: **O(1)**
""",
            code=r"""
class SumOfSquareNumbers {
public:
    bool judgeSquareSum(int c) {
        for (int p = 2; static_cast<long long>(p) * p <= c; ++p) {
            int exponent = 0;
            for (; c % p == 0; c /= p) ++exponent;
            if (p % 4 == 3 && exponent % 2 == 1) return false;
        }
        return c % 4 != 3;
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(c) {
  const z = c, F = []; A.step(`Factorize ${c}.`, A.vars({ rest: c })); for (let p = 2; p * p <= c; p++) { let e = 0; while (c % p === 0) { c /= p; e++; } if (!e) { A.step(`${p} is not a factor.`, A.vars({ rest: c })); continue; } F.push(`${p}^${e}`); const b = p % 4 === 3 && e % 2; A.step(`Factor ${p} with exponent ${e}; ${p} leaves ${p % 4} when divided by 4${b ? ': an odd exponent is not allowed' : ''}.`, A.arr('factors', F, { noIdx: true, hl: { [F.length - 1]: b ? 'bad' : 'ok' } }), A.vars({ rest: c })); if (b) { A.step(`${z} is not a sum of two squares.`, A.text('Result', false, 'bad')); return; } } const o = c % 4 !== 3; A.step(`The rest ${c} leaves ${c % 4} when divided by 4: ${o ? 'fine' : 'not allowed'}.`, A.arr('factors', F, { noIdx: true })); A.step(`${z} is ${o ? '' : 'not '}a sum of two squares.`, A.text('Result', o, o ? 'ok' : 'bad'));
}
A.scenario('Even exponent of 3', 'c = 90', () => run(90));
A.scenario('Odd exponent of 7', 'c = 140', () => run(140));
""",
        ),
        dict(
            name='Close in from both sides',
            idea='Compare the sum of squares with c and move the pointer that brings it closer.',
            approach=r"""
**Two pointers.** Start with `a = 0` and `b = ⌊√c⌋`. If the sum is too small, only a larger `a` helps; if too large, only a smaller `b`. No possible pair is skipped. The sum needs `long long`.

* Time: **O(√c)** — one of the pointers moves in each step.
* Space: **O(1)**
""",
            code=r"""
class SumOfSquareNumbers {
public:
    bool judgeSquareSum(int c) {
        long long a = 0, b = static_cast<long long>(std::sqrt(c));
        while (a <= b) {
            long long sum = a * a + b * b;
            if (sum == c) return true;
            if (sum < c) ++a;
            else --b;
        }
        return false;
    }
};
""",
            trace=r"""
function run(c) {
  let a = 0, b = Math.floor(Math.sqrt(c)); const L = [...Array(b + 1).keys()]; A.step(`Numbers up to √${c}.`, A.arr('numbers', L), A.arr('squares', L.map(x => x * x))); while (a <= b) { const s = a * a + b * b; A.step(`${a}² + ${b}² = ${s}: ${s === c ? 'found' : s < c ? 'too small, raise a' : 'too large, lower b'}.`, A.arr('numbers', L, { hl: { [a]: s === c ? 'ok' : 'cur', [b]: s === c ? 'ok' : 'alt' } }), A.vars({ a, b, sum: s })); if (s === c) { A.step(`${c} is a sum of two squares.`, A.text('Result', true, 'ok')); return; } if (s < c) a++; else b--; } A.step('The pointers passed each other: no pair exists.', A.text('Result', false, 'bad'));
}
A.scenario('Found', 'c = 65', () => run(65));
A.scenario('Not possible', 'c = 43', () => run(43));
""",
        ),
    ],
)
