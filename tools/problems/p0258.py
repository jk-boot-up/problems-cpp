"""258. Add Digits"""

PROBLEM = dict(
    num=258,
    slug='add-digits',
    title='Add Digits',
    diff='Easy',
    topic='Math',
    spec=r"""
Given a non-negative integer `num`, repeatedly add its digits until one digit remains, and return it.

**Example**
```
38 → 3 + 8 = 11 → 1 + 1 = 2
0  → 0
```

**Constraints**
* `0 <= num <= 2^31 - 1`
""",
    test=r"""
static AddDigits solution;

static void roots(int num, int expected) { expectEqual(expected, solution.addDigits(num)); }

TEST(rootsTable) {
    roots(38, 2);
    roots(0, 0);
    roots(9, 9);
    roots(10, 1);
    roots(18, 9);
    roots(19, 1);
    roots(2147483647, 1);
}
""",
    versions=[
        dict(
            name='Repeated digit sums',
            idea='Literally add the digits until one is left.',
            approach=r"""
**Simulation.** While `num >= 10`, replace it with the sum of its digits.

* Time: **O(log n)** — the first sum reads every digit; later sums are tiny.
* Space: **O(1)**.
""",
            code=r"""
class AddDigits {
public:
    int addDigits(int num) {
        while (num >= 10) {
            int sum = 0;
            for (int n = num; n > 0; n /= 10) sum += n % 10;
            num = sum;
        }
        return num;
    }
};
""",
            tc='log',
            sc='1',
            trace=r"""
function run(num) {
  A.step(`Start with ${num}.`, A.chars('digits', String(num)));
  let n = num;
  while (n >= 10) { const d = [...String(n)].map(Number), s = d.reduce((a, b) => a + b, 0); A.step(`${d.join(' + ')} = ${s}.`, A.chars('digits', String(n), { hl: Object.fromEntries(d.map((_, i) => [i, 'cur'])) }), A.vars({ sum: s })); n = s; }
  A.step(`${n} has one digit. Stop.`, A.chars('digits', String(n), { hl: { 0: 'ok' } }));
  A.step(`Answer: ${n}.`, A.text('Result', n, 'ok'));
}
A.scenario('Two rounds', 'num = 38', () => run(38));
""",
        ),
        dict(
            name='Digital root formula',
            idea='A number and its digit sum leave the same remainder mod 9, so the answer is the digital root.',
            approach=r"""
**Mod 9.** Since `10 ≡ 1 (mod 9)`, a number and its digit sum are congruent mod 9, and so is the final digit. That digit is between 1 and
9 for positive input, so it equals `1 + (num - 1) % 9`. Zero stays zero.

* Time: **O(1)** — one division with remainder.
* Space: **O(1)**.
""",
            code=r"""
class AddDigits {
public:
    int addDigits(int num) { return num == 0 ? 0 : 1 + (num - 1) % 9; }
};
""",
            trace=r"""
function run(num) {
  A.step(`Find the final digit of ${num}. Adding digits never changes the remainder mod 9, because 10 leaves remainder 1.`, A.vars({ num, 'num mod 9': num % 9 }));
  let n = num;
  while (n >= 10) { const d = [...String(n)].map(Number), s = d.reduce((a, b) => a + b, 0); A.step(`Check: ${d.join(' + ')} = ${s} (still ${s % 9} mod 9).`, A.chars('digits', String(n)), A.vars({ sum: s, 'mod 9': s % 9 })); n = s; }
  const r = num === 0 ? 0 : 1 + (num - 1) % 9;
  A.step(`Formula: 1 + (${num} − 1) mod 9 = ${r}. The shift by one maps a remainder of 0 to 9 instead of 0.`, A.vars({ formula: r }));
  A.step(`The digital root of ${num} is ${r}.`, A.text('Result', r, 'ok'));
}
A.scenario('Two rounds', 'num = 38', () => run(38));
A.scenario('Multiple of 9', 'num = 99', () => run(99));
""",
        ),
    ],
)
