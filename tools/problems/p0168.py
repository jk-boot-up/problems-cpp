"""168. Excel Sheet Column Title"""

PROBLEM = dict(
    num=168,
    slug='excel-sheet-column-title',
    title='Excel Sheet Column Title',
    diff='Easy',
    topic='Math',
    spec=r"""
Given a positive integer `columnNumber`, return its column title as it appears in a spreadsheet: `1 → A`, `26 → Z`, `27 → AA`,
`28 → AB`, …

**Example**
```
1   → "A"
28  → "AB"
701 → "ZY"
```

**Constraints**
* `1 <= columnNumber <= 2^31 - 1`
""",
    test=r"""
static ExcelColumnTitle solution;

static void titles(int n, const std::string& expected) { expectEqual(expected, solution.convertToTitle(n)); }

TEST(titlesTable) {
    titles(1, "A");
    titles(26, "Z");
    titles(27, "AA");
    titles(28, "AB");
    titles(52, "AZ");
    titles(701, "ZY");
    titles(702, "ZZ");
    titles(703, "AAA");
    titles(2147483647, "FXSHRXW");
}
""",
    versions=[
        dict(
            name='Length first',
            idea='Subtract all shorter titles, then convert as a usual number in base 26.',
            approach=r"""
**Groups by length.** There are 26 titles with one letter, 26² with two, and so on. After all shorter groups are subtracted, the rest is the index inside the group, counted from 0. This index is an ordinary number in base 26 with a fixed number of places, where A stands for 0.

* Time: **O(log n)** — one step per letter.
* Space: **O(1)** — besides the result.
""",
            code=r"""
class ExcelColumnTitle {
public:
    std::string convertToTitle(int columnNumber) {
        long long index = columnNumber - 1LL, size = 26;
        int length = 1;
        while (index >= size) {
            index -= size;
            size *= 26;
            ++length;
        }
        std::string title(length, '\0');
        for (int i = length - 1; i >= 0; --i) {
            title[i] = static_cast<char>('A' + index % 26);
            index /= 26;
        }
        return title;
    }
};
""",
            tc='logn',
            sc='1',
            trace=r"""
function run(n) {
  let i = n - 1, s = 26, l = 1; A.step(`Count from 0: index ${i}.`, A.vars({ index: i })); while (i >= s) { A.step(`${s} titles have ${l} letter${l > 1 ? 's' : ''}: subtract them.`, A.vars({ index: i - s, letters: l + 1 })); i -= s; s *= 26; l++; } A.step(`The title has ${l} letter${l > 1 ? 's' : ''} and the index ${i} among them.`, A.vars({ index: i, letters: l })); const T = new Array(l).fill('?'); for (let k = l - 1; k >= 0; k--) { const r = i % 26; T[k] = String.fromCharCode(65 + r); A.step(`${i} mod 26 = ${r}: ${T[k]}.`, A.chars('title', T, { hl: { [k]: 'ok' } }), A.vars({ index: Math.floor(i / 26) })); i = Math.floor(i / 26); } A.step(`${T.join('')}.`, A.text('Result', T.join(''), 'ok'));
}
A.scenario('Two letters', '28', () => run(28));
A.scenario('Three letters', '703', () => run(703));
""",
        ),
        dict(
            name='Bijective base-26',
            idea='Base 26 with digits 1..26 instead of 0..25, so subtract one before each step.',
            approach=r"""
**Shift then divide.** Titles are base 26 with no zero digit. Subtract 1 so the last letter becomes `(n - 1) % 26` (0 → `A`, 25 → `Z`),
then continue with `(n - 1) / 26`. Letters come out last-first, so reverse at the end.

* Time: **O(log₂₆ n)** — one letter per step.
* Space: **O(1)** — at most 7 letters.
""",
            code=r"""
class ExcelColumnTitle {
public:
    std::string convertToTitle(int columnNumber) {
        std::string sb;
        while (columnNumber > 0) {
            --columnNumber;
            sb += static_cast<char>('A' + columnNumber % 26);
            columnNumber /= 26;
        }
        std::reverse(sb.begin(), sb.end());
        return sb;
    }
};
""",
            trace=r"""
function run(n) {
  A.step(`Convert ${n}. There is no zero letter, so each round first subtracts 1, then takes the remainder mod 26.`, A.vars({ n }));
  let out = '';
  while (n > 0) {
    const m = n - 1, ch = String.fromCharCode(65 + (m % 26));
    out = ch + out;
    A.step(`${n} − 1 = ${m}; ${m} mod 26 = ${m % 26} → '${ch}'. Continue with ${m} ÷ 26 = ${Math.floor(m / 26)}.`, A.vars({ n, 'n - 1': m, letter: ch }), A.chars('title', out, { hl: { 0: 'cur' } }));
    n = Math.floor(m / 26);
  }
  A.step(`Nothing left. The title is ${out}.`, A.text('Result', out, 'ok'));
}
A.scenario('Two letters', '28', () => run(28));
A.scenario('Z boundary', '701', () => run(701));
""",
        ),
    ],
)
