"""1323. Maximum 69 Number"""

PROBLEM = dict(
    num=1323,
    slug='maximum-69-number',
    title='Maximum 69 Number',
    diff='Easy',
    topic='Greedy',
    spec=r"""
`num` consists of the digits 6 and 9. Change at most one digit (6 to 9 or 9 to 6) to get the largest number.

**Example**
```
9669 → 9969
9996 → 9999
9999 → 9999
```

**Constraints**
* `1 <= num <= 10^4`
""",
    test=r"""
static Maximum69Number solution;

TEST(examples) {
    expectEqual(9969, solution.maximum69Number(9669));
    expectEqual(9999, solution.maximum69Number(9996));
    expectEqual(9999, solution.maximum69Number(9999));
    expectEqual(9, solution.maximum69Number(6));
}
""",
    versions=[
        dict(
            name='Replace in the string',
            idea='Convert to text and replace the first 6.',
            approach=r"""
**Library call.** `find` gives the position of the leftmost 6, and only this digit is changed.

* Time: **O(log n)** — the number of digits.
* Space: **O(log n)** — the text.
""",
            code=r"""
class Maximum69Number {
public:
    int maximum69Number(int num) {
        std::string digits = std::to_string(num);
        std::size_t six = digits.find('6');
        if (six != std::string::npos) digits[six] = '9';
        return std::stoi(digits);
    }
};
""",
            tc='logn',
            sc='logn',
            trace=r"""
function run(n) {
  const s = String(n), k = s.indexOf('6'); A.step('Write the number as text.', A.chars('num', s)); for (let i = 0; i < s.length; i++) { A.step(s[i] === '6' ? `The first 6 is at ${i}.` : `Position ${i} is 9: go on.`, A.chars('num', s, { hl: { [i]: s[i] === '6' ? 'ok' : 'cur' } })); if (i === k) break; } const r = s.replace('6', '9'); A.step(k < 0 ? 'No 6 found.' : 'Replace it by 9.', A.chars('new', r, { hl: k < 0 ? {} : { [k]: 'ok' } })); A.step(`Result: ${r}.`, A.text('Result', r, 'ok'));
}
A.scenario('Six after a nine', 'num = 9669', () => run(9669));
""",
        ),
        dict(
            name='Raise the first 6',
            idea='The leftmost 6 has the largest place value; turning it into 9 adds the most.',
            approach=r"""
**Arithmetic only.** Go through the digits from the right and remember the place value of the last 6 seen: it is the leftmost one. Adding 3 times this value turns it into 9. If there is no 6, the value stays 0.

* Time: **O(log n)** — one step per digit.
* Space: **O(1)**
""",
            code=r"""
class Maximum69Number {
public:
    int maximum69Number(int num) {
        int place = 0;
        for (int p = 1, rest = num; rest > 0; p *= 10, rest /= 10)
            if (rest % 10 == 6) place = p;
        return num + 3 * place;
    }
};
""",
            trace=r"""
function run(n) {
  const s = String(n); let q = 0, p = 1; A.step('Look for the leftmost 6, going from right to left.', A.chars('num', s)); for (let i = s.length - 1; i >= 0; i--, p *= 10) { const six = s[i] === '6'; if (six) q = p; A.step(six ? `A 6 with place value ${p}: remember it.` : 'A 9: nothing to gain.', A.chars('num', s, { hl: { [i]: six ? 'ok' : 'cur' } }), A.vars({ place: q })); } A.step(q ? `Add 3 × ${q}: ${n + 3 * q}.` : 'There is no 6: keep the number.', A.text('Result', n + 3 * q, 'ok'));
}
A.scenario('Two sixes', 'num = 9669', () => run(9669));
A.scenario('No six', 'num = 9999', () => run(9999));
""",
        ),
    ],
)
