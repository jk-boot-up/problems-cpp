"""2520. Count the Digits That Divide a Number"""

PROBLEM = dict(
    num=2520,
    slug='count-the-digits-that-divide-a-number',
    title='Count the Digits That Divide a Number',
    diff='Easy',
    topic='Math',
    spec=r"""
Return how many digits of `num` divide `num`; repeated digits count each time. `num` contains no 0.

**Example**
```
7    → 1
121  → 2
1248 → 4
```

**Constraints**
* `1 <= num <= 10^9`
""",
    test=r"""
static DigitsThatDivide solution;

TEST(examples) {
    expectEqual(1, solution.countDigits(7));
    expectEqual(2, solution.countDigits(121));
    expectEqual(4, solution.countDigits(1248));
    expectEqual(0, solution.countDigits(757));
}
""",
    versions=[
        dict(
            name='Count each digit once',
            idea='Test the digits 1 to 9 once and add how often each occurs.',
            approach=r"""
**Ten counters.** Count the digits first. At most nine divisions are needed, however long the number is.

* Time: **O(log num)** — one step per digit, plus nine tests.
* Space: **O(1)** — ten counters.
""",
            code=r"""
class DigitsThatDivide {
public:
    int countDigits(int num) {
        std::vector<int> times(10);
        for (char c : std::to_string(num)) ++times[c - '0'];
        int count = 0;
        for (int d = 1; d < 10; ++d)
            if (times[d] > 0 && num % d == 0) count += times[d];
        return count;
    }
};
""",
            tc='logn',
            sc='1',
            trace=r"""
function run(n) {
  const t = new Array(10).fill(0); [...String(n)].forEach(c => t[+c]++); let c = 0; A.step('Count how often each digit occurs.', A.chars('num', String(n)), A.arr('times', t)); for (let d = 1; d < 10; d++) { if (!t[d]) continue; const o = n % d === 0; if (o) c += t[d]; A.step(`${d} occurs ${t[d]} time${t[d] > 1 ? 's' : ''} and ${o ? 'divides' : 'does not divide'} ${n}.`, A.arr('times', t, { hl: { [d]: o ? 'ok' : 'bad' } }), A.vars({ count: c })); } A.step(`${c} digit${c === 1 ? '' : 's'}.`, A.text('Result', c, 'ok'));
}
A.scenario('Repeated digits', '1121224', () => run(1121224));
""",
        ),
        dict(
            name='Split off the digits',
            idea='Take the last digit with modulo 10 until nothing is left.',
            approach=r"""
**Modulo and division.** `rest % 10` is the last digit, `rest / 10` removes it. Test each digit against the original number.

* Time: **O(log num)** — one step per digit.
* Space: **O(1)**
""",
            code=r"""
class DigitsThatDivide {
public:
    int countDigits(int num) {
        int count = 0;
        for (int rest = num; rest > 0; rest /= 10)
            if (num % (rest % 10) == 0) ++count;
        return count;
    }
};
""",
            trace=r"""
function run(n) {
  let c = 0, r = n; const s = String(n); let i = s.length - 1; A.step(`Test each digit of ${n}.`, A.chars('num', s), A.vars({ rest: r })); while (r) { const d = r % 10, o = n % d === 0; if (o) c++; r = Math.floor(r / 10); A.step(`${n} mod ${d} = ${n % d}: ${d} ${o ? 'divides it' : 'does not divide it'}.`, A.chars('num', s, { hl: { [i--]: o ? 'ok' : 'bad' } }), A.vars({ rest: r, count: c })); } A.step(`${c} digit${c === 1 ? '' : 's'}.`, A.text('Result', c, 'ok'));
}
A.scenario('All digits divide', '1248', () => run(1248));
A.scenario('Some digits divide', '3672', () => run(3672));
""",
        ),
    ],
)
