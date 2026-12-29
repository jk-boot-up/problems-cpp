"""507. Perfect Number"""

PROBLEM = dict(
    num=507,
    slug='perfect-number',
    title='Perfect Number',
    diff='Easy',
    topic='Number Theory',
    spec=r"""
Return whether `num` equals the sum of its positive divisors without the number itself.

**Example**
```
28 → true   (1 + 2 + 4 + 7 + 14)
7  → false
```

**Constraints**
* `1 <= num <= 10^8`
""",
    test=r"""
static PerfectNumber solution;

TEST(examples) {
    expectTrue(solution.checkPerfectNumber(28));
    expectFalse(solution.checkPerfectNumber(7));
    expectTrue(solution.checkPerfectNumber(6));
    expectFalse(solution.checkPerfectNumber(1));
    expectTrue(solution.checkPerfectNumber(33550336));
    expectFalse(solution.checkPerfectNumber(99999999));
}
""",
    versions=[
        dict(
            name='Add up divisor pairs',
            idea='Each divisor d up to the square root brings its partner num / d.',
            approach=r"""
**Square root.** Start with 1. For every `d` from 2 with `d · d <= num` that divides the number, add `d` and `num / d`, but a square root only once.

* Time: **O(√num)** — at most 10^4 steps.
* Space: **O(1)**
""",
            code=r"""
class PerfectNumber {
public:
    bool checkPerfectNumber(int num) {
        int sum = 1;
        for (int d = 2; d * d <= num; ++d) {
            if (num % d != 0) continue;
            sum += d;
            if (d * d != num) sum += num / d;
        }
        return num > 1 && sum == num;
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(n) {
  let s = 1; const D = [1]; A.step('1 divides every number.', A.arr('divisors', D, { noIdx: true }), A.vars({ sum: s })); for (let d = 2; d * d <= n; d++) { const o = n % d === 0; if (o) { s += d; D.push(d); if (d * d !== n) { s += n / d; D.push(n / d); } } A.step(o ? `${d} divides ${n}: add ${d}${d * d !== n ? ` and ${n / d}` : ''}.` : `${d} does not divide ${n}.`, A.arr('divisors', D, { noIdx: true }), A.vars({ sum: s })); } A.step(`The sum is ${s}: ${s === n ? 'perfect' : 'not perfect'}.`, A.text('Result', s === n, s === n ? 'ok' : 'bad'));
}
A.scenario('Perfect', '28', () => run(28));
A.scenario('Sum too large', '36', () => run(36));
""",
        ),
        dict(
            name="Euclid's formula",
            idea='Every even perfect number has the form 2^(p-1) · (2^p - 1) with a prime 2^p - 1.',
            approach=r"""
**Known form.** Euclid and Euler proved that the even perfect numbers are exactly those of this form; no odd one exists below 10^1500. For the primes 2, 3, 5, 7 and 13, `2^p - 1` is prime, and larger exponents exceed the limit.

* Time: **O(log num)** — one test per exponent.
* Space: **O(1)**
""",
            code=r"""
class PerfectNumber {
public:
    bool checkPerfectNumber(int num) {
        for (int p : std::vector<int>{2, 3, 5, 7, 13})
            if ((1 << (p - 1)) * ((1 << p) - 1) == num) return true;
        return false;
    }
};
""",
            trace=r"""
function run(n) {
  A.step(`Is ${n} of the form 2^(p−1) · (2^p − 1)?`, A.arr('p', [2, 3, 5, 7, 13], { noIdx: true })); const P = [2, 3, 5, 7, 13]; for (let i = 0; i < 5; i++) { const p = P[i], v = 2 ** (p - 1) * (2 ** p - 1), o = v === n; A.step(`p = ${p}: ${2 ** (p - 1)} × ${2 ** p - 1} = ${v}${o ? ', a match' : ''}.`, A.arr('p', P, { noIdx: true, hl: { [i]: o ? 'ok' : 'bad' } })); if (o) { A.step(`${n} is perfect.`, A.text('Result', true, 'ok')); return; } } A.step(`${n} is not perfect.`, A.text('Result', false, 'bad'));
}
A.scenario('A large perfect number', '8128', () => run(8128));
A.scenario('Not perfect', '100', () => run(100));
""",
        ),
    ],
)
