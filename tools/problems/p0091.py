"""91. Decode Ways"""

PROBLEM = dict(
    num=91,
    slug='decode-ways',
    title='Decode Ways',
    diff='Medium',
    topic='1D DP',
    spec=r"""
Letters map to numbers `A=1 … Z=26`. Given a digit string `s`, return how many ways it can be decoded. `"06"` is not valid (no leading zeros).

**Example**
```
"12" → 2 ("AB", "L"),   "226" → 3,   "06" → 0
```

**Constraints**
* `1 <= s.length <= 100`; digits only.
""",
    test=r"""
static DecodeWays solution;

static void counts(const std::string& s, int expected) { expectEqual(expected, solution.numDecodings(s)); }

TEST(countsTable) {
    counts("12", 2);
    counts("226", 3);
    counts("06", 0);
    counts("10", 1);
    counts("2101", 1);
    counts("11106", 2);
}
""",
    versions=[
        dict(
            name='Recursion',
            idea='Read one or two digits and decode the rest.',
            approach=r"""
**Direct translation.** A zero cannot start a letter. Otherwise, take one digit, and also two digits if they are at most 26. The same rests are decoded again and again.

* Time: **O(2ⁿ)** — up to two calls per digit.
* Space: **O(n)** — recursion depth.
""",
            code=r"""
class DecodeWays {
public:
    int numDecodings(const std::string& s) { return count(s, 0); }

private:
    int count(const std::string& s, int i) {
        if (i == std::ssize(s)) return 1;
        if (s[i] == '0') return 0;
        int ways = count(s, i + 1);
        if (i + 1 < std::ssize(s) && std::stoi(s.substr(i, 2)) <= 26) ways += count(s, i + 2);
        return ways;
    }
};
""",
            tc='exp',
            sc='n',
            trace=r"""
function run(s) {
  let n = 0; const P = []; const V = (i, l, c) => [A.chars('s', s, { hl: Object.fromEntries([...Array(l).keys()].map(k => [i + k, c])) }), A.arr('letters', P, { noIdx: true }), A.vars({ found: n })]; A.step('Begin at the first digit.', V(0, 0, '')); const f = i => { if (i === s.length) { n++; A.step(`All digits are used: ${P.join('')}.`, V(0, s.length, 'ok')); return 1; } if (s[i] === '0') { A.step('No letter begins with 0.', V(i, 1, 'bad')); return 0; } let w = 0; for (const l of [1, 2]) { const t = +s.slice(i, i + l); if (i + l > s.length) continue; if (t > 26) { A.step(`${t} is above 26.`, V(i, l, 'bad')); continue; } P.push(String.fromCharCode(64 + t)); A.step(`Read ${t} as ${P.at(-1)}.`, V(i, l, 'cur')); w += f(i + l); P.pop(); } return w; }; const r = f(0); A.step(`${r} way${r === 1 ? '' : 's'}.`, A.text('Result', r, 'ok'));
}
A.scenario('Three ways', '226', () => run('226'));
A.scenario('Zero inside', '2101', () => run('2101'));
""",
        ),
        dict(
            name='Two rolling variables',
            idea='ways(i) = ways(i−1) if the last digit is 1–9, plus ways(i−2) if the last two digits form 10–26.',
            approach=r"""
**Fibonacci-like DP.** `cur = (one-digit valid ? prev1 : 0) + (two-digit 10..26 ? prev2 : 0)`, shifting the two previous counts forward.

* Time: **O(n)** — one pass.
* Space: **O(1)** — two counts.
""",
            code=r"""
class DecodeWays {
public:
    int numDecodings(const std::string& s) {
        int prev2 = 1, prev1 = s[0] == '0' ? 0 : 1;
        for (int i = 1; i < std::ssize(s); ++i) {
            int cur = 0;
            if (s[i] != '0') cur += prev1;
            int two = (s[i - 1] - '0') * 10 + (s[i] - '0');
            if (two >= 10 && two <= 26) cur += prev2;
            prev2 = prev1;
            prev1 = cur;
        }
        return prev1;
    }
};
""",
            trace=r"""
function run(s) {
  const ways = [1, s[0] === '0' ? 0 : 1];
  A.step(`ways[i] counts decodings of the first i digits. ways[0] = 1 (empty), ways[1] = ${ways[1]}.`, A.chars('s', s), A.arr('ways', ways));
  for (let i = 1; i < s.length; i++) {
    let cur = 0; const one = s[i] !== '0', two = +s.slice(i - 1, i + 1);
    if (one) cur += ways[i];
    if (two >= 10 && two <= 26) cur += ways[i - 1];
    ways.push(cur);
    A.step(`Digit ${s[i]}: ${one ? `alone it is a letter (+${ways[i]})` : 'a lone 0 is not a letter'}; "${s.slice(i - 1, i + 1)}" ${two >= 10 && two <= 26 ? `is a letter too (+${ways[i - 1]})` : 'is not a letter'}. Total ${cur}.`, A.chars('s', s, { hl: { [i]: 'cur', [i - 1]: two >= 10 && two <= 26 ? 'sel' : '' } }), A.arr('ways', ways, { hl: { [i + 1]: 'ok' } }));
  }
  A.step(`${ways[s.length]} ways.`, A.text('Result', ways[s.length], 'ok'));
}
A.scenario('226', 's = "226"', () => run('226'));
A.scenario('With zeros', 's = "11106"', () => run('11106'));
""",
        ),
    ],
)
