"""171. Excel Sheet Column Number"""

PROBLEM = dict(
    num=171,
    slug='excel-sheet-column-number',
    title='Excel Sheet Column Number',
    diff='Easy',
    topic='Math',
    spec=r"""
Given a column title as shown in a spreadsheet, return its column number (`A → 1`, `Z → 26`, `AA → 27`, …).

**Example**
```
"A"  → 1
"AB" → 28
"ZY" → 701
```

**Constraints**
* `1 <= columnTitle.length <= 7`, upper-case letters, value at most `2^31 - 1`
""",
    test=r"""
static ExcelColumnNumber solution;

static void numbers(const std::string& title, int expected) { expectEqual(expected, solution.titleToNumber(title)); }

TEST(numbersTable) {
    numbers("A", 1);
    numbers("Z", 26);
    numbers("AA", 27);
    numbers("AB", 28);
    numbers("ZY", 701);
    numbers("AAA", 703);
    numbers("FXSHRXW", 2147483647);
}
""",
    versions=[
        dict(
            name='Place values from the right',
            idea='Multiply each letter by its power of 26 and add everything.',
            approach=r"""
**Like in the decimal system.** The last letter counts 1, the one before 26, then 26² and so on. The power is kept in a separate variable, which must be a `long long`, since it is multiplied once more after the last letter.

* Time: **O(n)** — one step per letter.
* Space: **O(1)**
""",
            code=r"""
class ExcelColumnNumber {
public:
    int titleToNumber(const std::string& columnTitle) {
        long long number = 0, power = 1;
        for (int i = std::ssize(columnTitle) - 1; i >= 0; --i) {
            number += (columnTitle[i] - 'A' + 1) * power;
            power *= 26;
        }
        return static_cast<int>(number);
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(s) {
  let n = 0, p = 1; A.step('Begin with the last letter.', A.chars('columnTitle', s)); for (let i = s.length - 1; i >= 0; i--) { const v = s.charCodeAt(i) - 64; n += v * p; A.step(`${s[i]} = ${v}, place value ${p}: add ${v * p}.`, A.chars('columnTitle', s, { hl: { [i]: 'cur' } }), A.vars({ number: n, 'place value': p })); p *= 26; } A.step(`${n}.`, A.text('Result', n, 'ok'));
}
A.scenario('Two letters', '"AB"', () => run('AB'));
A.scenario('Four letters', '"BEST"', () => run('BEST'));
""",
        ),
        dict(
            name="Horner's rule in base 26",
            idea='Read the title like a base-26 number whose digits are A = 1 … Z = 26.',
            approach=r"""
**Horner's rule.** Scan left to right: `result = result * 26 + (letter - 'A' + 1)`.

* Time: **O(n)** — one step per letter.
* Space: **O(1)**.
""",
            code=r"""
class ExcelColumnNumber {
public:
    int titleToNumber(const std::string& columnTitle) {
        int result = 0;
        for (int i = 0; i < std::ssize(columnTitle); ++i) result = result * 26 + (columnTitle[i] - 'A' + 1);
        return result;
    }
};
""",
            trace=r"""
function run(t) {
  A.step(`Read "${t}" as a base-26 number where A = 1 and Z = 26.`, A.chars('title', t), A.vars({ result: 0 }));
  let r = 0;
  for (let i = 0; i < t.length; i++) {
    const d = t.charCodeAt(i) - 64, prev = r; r = r * 26 + d;
    A.step(`'${t[i]}' = ${d}. result = ${prev} × 26 + ${d} = ${r}.`, A.chars('title', t, { hl: { [i]: 'cur' } }), A.vars({ result: r }));
  }
  A.step(`"${t}" is column ${r}.`, A.text('Result', r, 'ok'));
}
A.scenario('Two letters', '"AB"', () => run('AB'));
A.scenario('Three letters', '"AAA"', () => run('AAA'));
""",
        ),
    ],
)
