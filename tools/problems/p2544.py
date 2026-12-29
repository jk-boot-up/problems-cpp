"""2544. Alternating Digit Sum"""

PROBLEM = dict(
    num=2544,
    slug='alternating-digit-sum',
    title='Alternating Digit Sum',
    diff='Easy',
    topic='Math',
    spec=r"""
The first (most significant) digit of `n` is positive, and the signs of the following digits alternate. Return the sum of all digits with their signs.

**Example**
```
521    → 4   (5 − 2 + 1)
111    → 1
886996 → 0
```

**Constraints**
* `1 <= n <= 10^9`
""",
    test=r"""
static AlternatingDigits solution;

TEST(examples) {
    expectEqual(4, solution.alternateDigitSum(521));
    expectEqual(1, solution.alternateDigitSum(111));
    expectEqual(0, solution.alternateDigitSum(886996));
}
""",
    versions=[
        dict(
            name='Read the text from the left',
            idea='Convert to text and alternate the sign.',
            approach=r"""
**Direct translation.** The sign begins with `+1` and changes after each digit.

* Time: **O(log n)** — one step per digit.
* Space: **O(log n)** — the text.
""",
            code=r"""
class AlternatingDigits {
public:
    int alternateDigitSum(int n) {
        int sum = 0, sign = 1;
        for (char c : std::to_string(n)) {
            sum += sign * (c - '0');
            sign = -sign;
        }
        return sum;
    }
};
""",
            tc='logn',
            sc='logn',
            trace=r"""
function run(n) {
  const s = String(n); let t = 0; A.step('Begin at the first digit with a plus.', A.chars('n', s), A.vars({ sum: 0 })); [...s].forEach((c, i) => { t += i % 2 ? -c : +c; A.step(`${i % 2 ? 'Subtract' : 'Add'} ${c}: ${t}.`, A.chars('n', s, { hl: { [i]: i % 2 ? 'bad' : 'ok' } }), A.vars({ sum: t })); }); A.step(`${t}.`, A.text('Result', t, 'ok'));
}
A.scenario('Three digits', '521', () => run(521));
A.scenario('Six digits', '886996', () => run(886996));
""",
        ),
        dict(
            name='From the right, without knowing the length',
            idea='Subtracting the old sum from each new digit makes the signs fit automatically.',
            approach=r"""
**Turn around each time.** Read the digits from right to left and set `sum = digit - sum`. This changes the sign of all digits read so far. The digit read last, the first one of the number, is positive, as required.

* Time: **O(log n)** — one step per digit.
* Space: **O(1)**
""",
            code=r"""
class AlternatingDigits {
public:
    int alternateDigitSum(int n) {
        int sum = 0;
        for (; n > 0; n /= 10) sum = n % 10 - sum;
        return sum;
    }
};
""",
            trace=r"""
function run(n) {
  const s = String(n); let t = 0; A.step('Begin at the last digit.', A.chars('n', s), A.vars({ sum: 0 })); for (let i = s.length - 1; i >= 0; i--) { const o = t; t = +s[i] - t; A.step(`${s[i]} − ${o < 0 ? `(${o})` : o} = ${t}.`, A.chars('n', s, { hl: { [i]: 'cur' } }), A.arr('signs so far', [...s].map((_, j) => (j < i ? '' : (j - i) % 2 ? '−' : '+')), { noIdx: true }), A.vars({ sum: t })); } A.step(`${t}.`, A.text('Result', t, 'ok'));
}
A.scenario('Three digits', '521', () => run(521));
A.scenario('Six digits', '886996', () => run(886996));
""",
        ),
    ],
)
