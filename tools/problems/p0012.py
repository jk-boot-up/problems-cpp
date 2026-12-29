"""12. Integer to Roman"""

PROBLEM = dict(
    num=12,
    slug='integer-to-roman',
    title='Integer to Roman',
    diff='Medium',
    topic='Array / String',
    spec=r"""
Convert an integer `num` (1 to 3999) to a Roman numeral. Use the standard symbols `I, V, X, L, C, D, M` and the
subtractive forms `IV, IX, XL, XC, CD, CM`. `I`, `X`, `C` and `M` may repeat up to three times in a row; `V`, `L` and `D` never repeat.

**Example 1**
```
Input:  num = 3749
Output: "MMMDCCXLIX"
```

**Example 2**
```
Input:  num = 58
Output: "LVIII"
```

**Constraints**
* `1 <= num <= 3999`
""",
    test=r"""
static IntegerToRoman solution;

static void converts(int num, const std::string& expected) { expectEqual(expected, solution.intToRoman(num)); }

TEST(convertsTable) {
    converts(3749, "MMMDCCXLIX");
    converts(58, "LVIII");
    converts(1994, "MCMXCIV");
    converts(4, "IV");
    converts(3999, "MMMCMXCIX");
    converts(1, "I");
}
""",
    versions=[
        dict(
            name='One table per decimal place',
            idea='Look up the symbols for thousands, hundreds, tens and ones.',
            approach=r"""
**Digits are independent.** Each decimal digit is written on its own, always after the same pattern. Four small tables hold all results, so the special cases such as 4 and 9 need no logic.

* Time: **O(1)** — four lookups.
* Space: **O(1)** — 34 short texts.
""",
            code=r"""
class IntegerToRoman {
    inline static const std::vector<std::string> THOUSANDS = {"", "M", "MM", "MMM"};
    inline static const std::vector<std::string> HUNDREDS = {"",  "C",  "CC",  "CCC",  "CD",
                                                             "D", "DC", "DCC", "DCCC", "CM"};
    inline static const std::vector<std::string> TENS = {"", "X", "XX", "XXX", "XL", "L", "LX", "LXX", "LXXX", "XC"};
    inline static const std::vector<std::string> ONES = {"", "I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX"};

public:
    std::string intToRoman(int num) {
        return THOUSANDS[num / 1000] + HUNDREDS[num / 100 % 10] + TENS[num / 10 % 10] + ONES[num % 10];
    }
};
""",
            tc='1',
            sc='1',
            trace=r"""
function run(n) {
  const T = [['thousands', ['', 'M', 'MM', 'MMM'], 1000], ['hundreds', ['', 'C', 'CC', 'CCC', 'CD', 'D', 'DC', 'DCC', 'DCCC', 'CM'], 100], ['tens', ['', 'X', 'XX', 'XXX', 'XL', 'L', 'LX', 'LXX', 'LXXX', 'XC'], 10], ['ones', ['', 'I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX'], 1]]; let o = ''; const D = String(n).padStart(4, '0'); A.step('Split the number into its digits.', A.chars('num', D)); T.forEach(([w, t, p], i) => { const d = Math.floor(n / p) % 10; o += t[d]; A.step(d ? `${d} ${w}: ${t[d]}.` : `No ${w}.`, A.chars('num', D, { hl: { [i]: 'cur' } }), A.arr(`table of ${w}`, t, { hl: { [d]: 'ok' } }), A.text('roman', o || '(empty)')); }); A.step(`${o}.`, A.text('Result', o, 'ok'));
}
A.scenario('All places are used', '3749', () => run(3749));
A.scenario('Zero in the middle', '2094', () => run(2094));
""",
        ),
        dict(
            name='Greedy value table',
            idea='Greedy: repeatedly take the largest value (including the six subtractive pairs) that still fits.',
            approach=r"""
**Greedy table.** Use a table of 13 values in descending order: `1000 M, 900 CM, 500 D, 400 CD, 100 C, 90 XC, 50 L, 40 XL, 10 X, 9 IX, 5 V, 4 IV, 1 I`.
While `num` is at least the current value, append its symbol and subtract.

* Time: **O(1)** — the output is at most 15 symbols, because num ≤ 3999.
* Space: **O(1)** — the fixed table and the output builder.
""",
            code=r"""
class IntegerToRoman {
    inline static const std::vector<int> VALUES = {1000, 900, 500, 400, 100, 90, 50, 40, 10, 9, 5, 4, 1};
    inline static const std::vector<std::string> SYMBOLS = {"M",  "CM", "D",  "CD", "C",  "XC", "L",
                                                            "XL", "X",  "IX", "V",  "IV", "I"};

public:
    std::string intToRoman(int num) {
        std::string sb;
        for (int i = 0; i < std::ssize(VALUES) && num > 0; ++i) {
            while (num >= VALUES[i]) {
                sb += SYMBOLS[i];
                num -= VALUES[i];
            }
        }
        return sb;
    }
};
""",
            trace=r"""
const VAL = [1000, 900, 500, 400, 100, 90, 50, 40, 10, 9, 5, 4, 1], SYM = ['M', 'CM', 'D', 'CD', 'C', 'XC', 'L', 'XL', 'X', 'IX', 'V', 'IV', 'I'];
function run(num) {
  let out = '';
  A.step(`Convert ${num}. Walk the value table from largest to smallest and take each value as many times as it fits.`, A.arr('values', VAL, { noIdx: true }), A.vars({ num, roman: '""' }));
  for (let i = 0; i < VAL.length && num > 0; i++) {
    if (num < VAL[i]) continue;
    while (num >= VAL[i]) {
      num -= VAL[i]; out += SYM[i];
      A.step(`${VAL[i]} fits, so append ${SYM[i]}. ${num} is left.`, A.arr('values', VAL, { noIdx: true, hl: VAL.map((_, t) => [t, t === i ? 'cur' : t < i ? 'dim' : '']) }), A.chars('roman', out, { hl: { [out.length - 1]: 'ok' } }), A.vars({ num }));
    }
  }
  A.step(`Done: ${out}.`, A.chars('roman', out, { hl: [...out].map((_, t) => [t, 'ok']) }), A.text('Result', out, 'ok'));
}
A.scenario('3749', 'num = 3749', () => run(3749));
A.scenario('1994', 'num = 1994', () => run(1994));
""",
        ),
    ],
)
