"""7. Reverse Integer"""

PROBLEM = dict(
    num=7,
    slug='reverse-integer',
    title='Reverse Integer',
    diff='Medium',
    topic='Math',
    spec=r"""
Reverse the digits of a signed 32-bit integer `x`. If the result overflows the 32-bit range, return 0. Assume no 64-bit integers are
available.

**Example**
```
123 → 321,   -123 → -321,   120 → 21,   1534236469 → 0
```

**Constraints**
* `-2^31 <= x <= 2^31 - 1`
""",
    test=r"""
static ReverseInteger solution;

static void reverses(int x, int expected) { expectEqual(expected, solution.reverse(x)); }

TEST(reversesTable) {
    reverses(123, 321);
    reverses(-123, -321);
    reverses(120, 21);
    reverses(0, 0);
    reverses(1534236469, 0);
    reverses(INT_MIN, 0);
    reverses(1463847412, 2147483641);
}
""",
    versions=[
        dict(
            name='Reverse the text',
            idea='Turn the digits around as text and check the range with a larger type.',
            approach=r"""
**Conversion.** Take the absolute value as a `long long`, since `-2147483648` has no positive counterpart in `int`. Reverse its text, parse it, and restore the sign. This breaks the rule of the original problem that no 64-bit numbers may be used, but it is easy to understand.

* Time: **O(log x)** — one step per digit.
* Space: **O(log x)** — the text.
""",
            code=r"""
class ReverseInteger {
public:
    int reverse(int x) {
        std::string digits = std::to_string(std::abs(static_cast<long long>(x)));
        long long value = std::stoll(std::string(digits.rbegin(), digits.rend()));
        if (x < 0) value = -value;
        return value < INT_MIN || value > INT_MAX ? 0 : static_cast<int>(value);
    }
};
""",
            tc='logn',
            sc='logn',
            trace=r"""
function run(x) {
  const s = String(Math.abs(x)); A.step('Leave the sign aside.', A.vars({ x }), A.chars('digits', s)); const r = [...s].reverse(); A.step('Reverse the text.', A.chars('digits', r)); const v = +r.join(''); A.step(r[0] === '0' && r.length > 1 ? `As a number: ${v}. Leading zeros disappear.` : `As a number: ${v}.`, A.vars({ value: v })); const w = x < 0 ? -v : v, o = w >= -2147483648 && w <= 2147483647; A.step(`With the sign: ${w}.`, A.vars({ value: w, smallest: -2147483648, largest: 2147483647 })); A.step(o ? 'It fits into the range.' : 'It is outside of the range: return 0.', A.text('Result', o ? w : 0, o ? 'ok' : 'bad'));
}
A.scenario('Negative number', '-123', () => run(-123));
A.scenario('Too large', '1534236469', () => run(1534236469));
A.scenario('Zero at the end', '120', () => run(120));
""",
        ),
        dict(
            name='Digit popping with overflow check',
            idea='Pop digits from the end and push them onto the result, checking for 32-bit overflow before each push.',
            approach=r"""
**Check before multiplying.** `rev * 10 + d` overflows exactly when `rev > MAX/10` (or equals it with `d > 7`), and symmetrically for the
minimum. C++'s `%` keeps the sign, so negative numbers work digit by digit.

* Time: **O(log x)** — one step per digit.
* Space: **O(1)** — one int.
""",
            code=r"""
class ReverseInteger {
public:
    int reverse(int x) {
        int rev = 0;
        while (x != 0) {
            int d = x % 10;
            x /= 10;
            if (rev > INT_MAX / 10 || (rev == INT_MAX / 10 && d > 7)) return 0;
            if (rev < INT_MIN / 10 || (rev == INT_MIN / 10 && d < -8)) return 0;
            rev = rev * 10 + d;
        }
        return rev;
    }
};
""",
            trace=r"""
function run(x) {
  let rev = 0;
  A.step(`Pop the last digit of x and push it onto rev, checking first that rev × 10 + digit still fits in 32 bits.`, A.vars({ x, rev }));
  while (x !== 0) {
    const d = x % 10; x = Math.trunc(x / 10);
    if (rev > 214748364 || (rev === 214748364 && d > 7) || rev < -214748364 || (rev === -214748364 && d < -8)) { A.step(`Pushing ${d} would overflow 32 bits, so the answer is 0.`, A.vars({ x, rev }), A.text('Result', 0, 'bad')); return; }
    rev = rev * 10 + d;
    A.step(`Pop ${d}: rev = ${rev}.`, A.vars({ x, rev }));
  }
  A.step(`Reversed: ${rev}.`, A.text('Result', rev, 'ok'));
}
A.scenario('Negative', 'x = -123', () => run(-123));
A.scenario('Overflow', 'x = 1534236469', () => run(1534236469));
""",
        ),
    ],
)
