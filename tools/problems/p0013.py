"""13. Roman to Integer"""

PROBLEM = dict(
    num=13,
    slug='roman-to-integer',
    title='Roman to Integer',
    diff='Easy',
    topic='Array / String',
    spec=r"""
Roman numerals use `I=1, V=5, X=10, L=50, C=100, D=500, M=1000`. Symbols are usually written largest to smallest,
except for six subtractive pairs: `IV=4, IX=9, XL=40, XC=90, CD=400, CM=900`. Convert a valid Roman numeral `s` to an integer.

**Example 1**
```
Input:  s = "LVIII"
Output: 58
```

**Example 2**
```
Input:  s = "MCMXCIV"
Output: 1994   (M + CM + XC + IV)
```

**Constraints**
* `1 <= s.length <= 15`
* `s` is a valid Roman numeral in the range `[1, 3999]`.
""",
    test=r"""
static RomanToInteger solution;

static void converts(const std::string& roman, int expected) { expectEqual(expected, solution.romanToInt(roman)); }

TEST(convertsTable) {
    converts("III", 3);
    converts("LVIII", 58);
    converts("MCMXCIV", 1994);
    converts("IV", 4);
    converts("MMMCMXCIX", 3999);
}
""",
    versions=[
        dict(
            name='Add everything, then correct',
            idea='Sum all symbols and subtract twice the small one for each special pair.',
            approach=r"""
**Correction afterwards.** In `IV`, the plain sum counts 1 + 5 = 6 instead of 4: twice the smaller value too much. Each of the six pairs occurs at most once in a valid number, so `contains` is enough to find them.

* Time: **O(n)** — one pass and six searches.
* Space: **O(1)**
""",
            code=r"""
class RomanToInteger {
public:
    int romanToInt(const std::string& s) {
        int sum = 0;
        for (char c : s) sum += value(c);
        auto contains = [&](const char* pair) { return s.find(pair) != std::string::npos; };
        if (contains("IV") || contains("IX")) sum -= 2;
        if (contains("XL") || contains("XC")) sum -= 20;
        if (contains("CD") || contains("CM")) sum -= 200;
        return sum;
    }

private:
    static int value(char c) {
        switch (c) {
            case 'I': return 1;
            case 'V': return 5;
            case 'X': return 10;
            case 'L': return 50;
            case 'C': return 100;
            case 'D': return 500;
            default: return 1000;
        }
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(s) {
  const V = { I: 1, V: 5, X: 10, L: 50, C: 100, D: 500, M: 1000 }; let t = 0; A.step('First add all values.', A.chars('s', s)); [...s].forEach((c, i) => { t += V[c]; A.step(`${c} = ${V[c]}.`, A.chars('s', s, { hl: { [i]: 'cur' } }), A.vars({ sum: t })); }); for (const [P, d] of [[['IV', 'IX'], 2], [['XL', 'XC'], 20], [['CD', 'CM'], 200]]) { const p = P.find(x => s.includes(x)), k = p ? s.indexOf(p) : -1; if (p) t -= d; A.step(p ? `${p} occurs: subtract ${d}.` : `Neither ${P.join(' nor ')}.`, A.chars('s', s, { hl: p ? { [k]: 'ok', [k + 1]: 'ok' } : {} }), A.vars({ sum: t })); } A.step(`${t}.`, A.text('Result', t, 'ok'));
}
A.scenario('Three special pairs', 'MCMXCIV', () => run('MCMXCIV'));
A.scenario('No special pair', 'LVIII', () => run('LVIII'));
""",
        ),
        dict(
            name='Look one ahead',
            idea="Add each symbol's value, but subtract it when a larger symbol follows (IV, IX, XL, ...).",
            approach=r"""
**Look one ahead.** For each symbol, if the next symbol is larger, this one is subtracted; otherwise it is added.

* Time: **O(n)** — one pass over the string.
* Space: **O(1)** — a fixed symbol table.
""",
            code=r"""
class RomanToInteger {
    static int value(char c) {
        switch (c) {
            case 'I': return 1;
            case 'V': return 5;
            case 'X': return 10;
            case 'L': return 50;
            case 'C': return 100;
            case 'D': return 500;
            case 'M': return 1000;
            default: throw std::invalid_argument(std::string("Not a Roman symbol: ") + c);
        }
    }

public:
    int romanToInt(const std::string& s) {
        int total = 0;
        for (int i = 0; i < std::ssize(s); ++i) {
            int v = value(s[i]);
            if (i + 1 < std::ssize(s) && v < value(s[i + 1])) {
                total -= v;
            } else {
                total += v;
            }
        }
        return total;
    }
};
""",
            trace=r"""
const V = { I: 1, V: 5, X: 10, L: 50, C: 100, D: 500, M: 1000 };
function run(s) {
  let total = 0;
  A.step('Read left to right. A symbol is subtracted when the next symbol is larger; otherwise it is added.', A.chars('s', s), A.vars({ total }));
  for (let i = 0; i < s.length; i++) {
    const v = V[s[i]], nx = i + 1 < s.length ? V[s[i + 1]] : 0;
    if (v < nx) { total -= v; A.step(`${s[i]} (${v}) is followed by the larger ${s[i + 1]} (${nx}), so subtract ${v}. Total is ${total}.`, A.chars('s', s, { hl: { [i]: 'bad', [i + 1]: 'sel' } }), A.vars({ total })); }
    else { total += v; A.step(`${s[i]} (${v}) is not followed by anything larger, so add ${v}. Total is ${total}.`, A.chars('s', s, { hl: { [i]: 'ok' } }), A.vars({ total })); }
  }
  A.step(`${s} equals ${total}.`, A.chars('s', s), A.text('Result', total, 'ok'));
}
A.scenario('With subtractive pairs', 's = "MCMXCIV"', () => run('MCMXCIV'));
A.scenario('Additive only', 's = "LVIII"', () => run('LVIII'));
""",
        ),
    ],
)
