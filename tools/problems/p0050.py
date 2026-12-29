"""50. Pow(x, n)"""

PROBLEM = dict(
    num=50,
    slug='powx-n',
    title='Pow(x, n)',
    diff='Medium',
    topic='Math',
    spec=r"""
Implement `pow(x, n)`: `x` raised to the integer power `n` (which may be negative).

**Example**
```
pow(2.0, 10) = 1024.0,   pow(2.1, 3) = 9.261,   pow(2.0, -2) = 0.25
```

**Constraints**
* `-100.0 < x < 100.0`; `-2^31 <= n <= 2^31 - 1`; the result fits in a double.
""",
    test=r"""
static PowXN solution;

TEST(examples) {
    expectNear(1024.0, solution.myPow(2.0, 10), 1e-9);
    expectNear(9.261, solution.myPow(2.1, 3), 1e-9);
    expectNear(0.25, solution.myPow(2.0, -2), 1e-12);
}

TEST(extremes) {
    expectEqual(1.0, solution.myPow(1.0, INT_MIN));
    expectEqual(0.0, solution.myPow(2.0, INT_MIN));
    expectEqual(1.0, solution.myPow(5.0, 0));
}
""",
    versions=[
        dict(
            name='Recursive fast power',
            idea='xⁿ = (x^(n/2))², times x when n is odd.',
            approach=r"""
**Divide and conquer.** `pow(x, n) = half * half` (times `x` if `n` is odd), where `half = pow(x, n / 2)`.

* Time: **O(log n)** — the exponent halves each call.
* Space: **O(log n)** — the recursion depth.
""",
            code=r"""
class PowXN {
public:
    double myPow(double x, int n) {
        long long e = n;
        return e < 0 ? 1 / power(x, -e) : power(x, e);
    }

private:
    double power(double x, long long e) {
        if (e == 0) return 1;
        double half = power(x, e / 2);
        return e % 2 == 0 ? half * half : half * half * x;
    }
};
""",
            tc='log',
            sc='log',
            trace=r"""
function run(x, n) {
  const calls = [];
  const p = e => { calls.push(`pow(${x}, ${e})`); A.step(`Call pow(${x}, ${e}).`, A.stack('calls', calls)); if (e === 0) { calls.pop(); return 1; } const h = p(Math.floor(e / 2)); const r = e % 2 ? h * h * x : h * h; calls.pop(); A.step(`pow(${x}, ${e}) = ${h}²${e % 2 ? ` × ${x}` : ''} = ${r}.`, A.stack('calls', calls), A.vars({ result: r })); return r; };
  A.step(`Result: ${p(n)}.`, A.text('Result', Math.pow(x, n), 'ok'));
}
A.scenario('2^10', 'x = 2, n = 10', () => run(2, 10));
""",
        ),
        dict(
            name='Iterative binary exponentiation',
            idea='Square the base and halve the exponent: each set bit of n multiplies one squared power into the result.',
            approach=r"""
**Exponentiation by squaring.** Use `long e = n` (so `-INT_MIN` does not overflow); if negative, use `1/x` and `-e`.
While `e > 0`: if its lowest bit is set, multiply the result by the current base; square the base; shift `e` right.

* Time: **O(log n)** — one step per bit of n.
* Space: **O(1)** — a few variables.
""",
            code=r"""
class PowXN {
public:
    double myPow(double x, int n) {
        long long e = n;
        if (e < 0) {
            x = 1 / x;
            e = -e;
        }
        double result = 1;
        while (e > 0) {
            if ((e & 1) == 1) result *= x;
            x *= x;
            e >>= 1;
        }
        return result;
    }
};
""",
            trace=r"""
function run(x, n) {
  let e = n, base = x, res = 1;
  const bits = e.toString(2).split('');
  A.step(`${x}^${n}: write ${n} in binary (${e.toString(2)}). Each 1-bit multiplies in one squared power of ${x}.`, A.arr('bits of n', bits, { noIdx: true }), A.vars({ result: res, base }));
  let k = 0;
  while (e > 0) {
    const on = e & 1;
    if (on) res *= base;
    A.step(`Bit ${k} is ${on}. ${on ? `Multiply result by base ${base}: result = ${res}.` : 'Skip.'} Then square the base: ${base} → ${base * base}.`, A.arr('bits of n', bits, { noIdx: true, hl: { [bits.length - 1 - k]: on ? 'ok' : 'dim' } }), A.vars({ result: res, base: base * base }));
    base *= base; e >>= 1; k++;
  }
  A.step(`${x}^${n} = ${res}, using ${k} squarings instead of ${n - 1} multiplications.`, A.text('Result', res, 'ok'));
}
A.scenario('2^10', 'x = 2, n = 10', () => run(2, 10));
A.scenario('3^13', 'x = 3, n = 13', () => run(3, 13));
""",
        ),
    ],
)
