"""29. Divide Two Integers"""

PROBLEM = dict(
    num=29,
    slug='divide-two-integers',
    title='Divide Two Integers',
    diff='Medium',
    topic='Bit Manipulation',
    spec=r"""
Divide two integers **without** using multiplication, division or mod. The quotient truncates toward zero. If the result overflows 32 bits,
return `2^31 - 1`.

**Example**
```
10 / 3 = 3,   7 / -3 = -2,   -2147483648 / -1 = 2147483647
```

**Constraints**
* `-2^31 <= dividend, divisor <= 2^31 - 1`; `divisor != 0`
""",
    test=r"""
static DivideTwoIntegers solution;

static void divides(int a, int b, int expected) { expectEqual(expected, solution.divide(a, b)); }

TEST(dividesTable) {
    divides(10, 3, 3);
    divides(7, -3, -2);
    divides(INT_MIN, -1, 2147483647);
    divides(INT_MIN, 1, INT_MIN);
    divides(1, 1, 1);
    divides(0, 5, 0);
    divides(2147483647, 2, 1073741823);
}
""",
    versions=[
        dict(
            name='Exponential subtraction',
            idea='Subtract the largest doubled divisor (divisor·2^k) that still fits, adding 2^k to the quotient each time.',
            approach=r"""
**Doubling.** Work with negative numbers (they have the larger range). Repeatedly find the largest `divisor << k` that still fits in the
remaining dividend, subtract it and add `1 << k` to the quotient. Handle the single overflow case `MIN / -1` first.

* Time: **O(log² n)** — at most 31 outer rounds, each doubling up to 31 times.
* Space: **O(1)** — a few ints.
""",
            code=r"""
class DivideTwoIntegers {
public:
    int divide(int dividend, int divisor) {
        if (dividend == INT_MIN && divisor == -1) return INT_MAX;
        bool negative = (dividend < 0) != (divisor < 0);
        int a = dividend > 0 ? -dividend : dividend, b = divisor > 0 ? -divisor : divisor;  // both <= 0
        int quotient = 0;  // kept negative too: 2^31 does not fit in an int, but -2^31 does
        while (a <= b) {
            int chunk = b, multiple = -1;
            while (chunk >= (INT_MIN >> 1) && a <= chunk + chunk) {
                chunk += chunk;
                multiple += multiple;
            }
            a -= chunk;
            quotient += multiple;
        }
        return negative ? quotient : -quotient;
    }
};
""",
            trace=r"""
function run(x, y) {
  let a = Math.abs(x), q = 0; const b = Math.abs(y);
  A.step(`Divide ${a} by ${b} using only subtraction and doubling.`, A.vars({ remaining: a, quotient: q }));
  while (a >= b) {
    let chunk = b, mult = 1; const ladder = [`${b}×1`];
    while (a >= chunk * 2) { chunk *= 2; mult *= 2; ladder.push(`${chunk / mult * mult}×${mult}`); }
    a -= chunk; q += mult;
    A.step(`Double ${b} until the next doubling would be too big: ${b} × ${mult} = ${chunk}. Subtract it; quotient += ${mult}.`, A.arr('doublings tried', ladder, { hl: { [ladder.length - 1]: 'ok' } }), A.vars({ remaining: a, quotient: q }));
  }
  const res = (x < 0) !== (y < 0) ? -q : q;
  A.step(`Remaining ${a} is less than ${b}. Apply the sign: ${res}.`, A.text('Result', res, 'ok'));
}
A.scenario('100 / 7', 'dividend = 100, divisor = 7', () => run(100, 7));
""",
        ),
        dict(
            name='Long division in base 2',
            idea='Decide each binary digit of the quotient from the highest to the lowest.',
            approach=r"""
**Shift and subtract.** If the shifted divisor `divisor · 2ⁱ` fits into the rest, bit `i` of the quotient is 1 and the amount is subtracted. This always takes 32 steps. Here, `long long` is used for simplicity; the original problem allows only 32-bit numbers, where one would calculate with negative values.

* Time: **O(log n)** — 32 steps for 32-bit numbers.
* Space: **O(1)**
""",
            code=r"""
class DivideTwoIntegers {
public:
    int divide(int dividend, int divisor) {
        long long rest = std::abs(static_cast<long long>(dividend)), d = std::abs(static_cast<long long>(divisor)),
                  quotient = 0;
        for (int i = 31; i >= 0; --i) {
            if (d << i > rest) continue;
            rest -= d << i;
            quotient |= 1LL << i;
        }
        if ((dividend < 0) != (divisor < 0)) quotient = -quotient;
        return static_cast<int>(std::min<long long>(quotient, INT_MAX));
    }
};
""",
            tc='logn',
            sc='1',
            trace=r"""
function run(a, b) {
  let r = Math.abs(a), q = 0; const d = Math.abs(b); let k = 0; while (d * 2 ** (k + 1) <= r) k++; A.step(`Divide ${r} by ${d}. The highest bit that can be set is ${k}.`, A.vars({ rest: r, divisor: d })); const B = []; for (let i = k; i >= 0; i--) { const v = d * 2 ** i, o = v <= r; if (o) { r -= v; q += 2 ** i; } B.push(o ? 1 : 0); A.step(`Bit ${i}: ${d} · ${2 ** i} = ${v} ${o ? `fits, ${r} is left` : 'is too large'}.`, A.chars('quotient', B.map(String), { hl: { [B.length - 1]: o ? 'ok' : 'bad' } }), A.vars({ rest: r, quotient: q })); } const s = (a < 0) !== (b < 0) ? -q : q; A.step(`The quotient is ${s}, the rest ${r} is ignored.`, A.text('Result', s, 'ok'));
}
A.scenario('Two positive numbers', '100 / 7', () => run(100, 7));
A.scenario('Different signs', '43 / -3', () => run(43, -3));
""",
        ),
    ],
)
