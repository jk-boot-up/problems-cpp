"""10. Regular Expression Matching"""

PROBLEM = dict(
    num=10,
    slug='regular-expression-matching',
    title='Regular Expression Matching',
    diff='Hard',
    topic='Multidimensional DP',
    spec=r"""
Implement full-string regular expression matching with `.` (any single character) and `*` (zero or more of the preceding element).

**Example**
```
s = "aa",  p = "a"     → false
s = "aa",  p = "a*"    → true
s = "ab",  p = ".*"    → true
s = "aab", p = "c*a*b" → true
```

**Constraints**
* `1 <= s.length <= 20`; `1 <= p.length <= 20`; every `*` follows a valid character.
""",
    test=r"""
static RegularExpressionMatching solution;

static void matches(const std::string& s, const std::string& p, bool expected) {
    expectEqual(expected, solution.isMatch(s, p));
}

TEST(matchesTable) {
    matches("aa", "a", false);
    matches("aa", "a*", true);
    matches("ab", ".*", true);
    matches("aab", "c*a*b", true);
    matches("mississippi", "mis*is*p*.", false);
    matches("ab", ".*c", false);
}
""",
    versions=[
        dict(
            name='Recursion',
            idea='Compare the first characters; a star is either skipped or used once more.',
            approach=r"""
**Direct translation.** If the second character of the pattern is a star, there are two ways: skip both pattern characters, or use one letter of `s` and keep the pattern. Otherwise the first characters must match, and both sides move on. The same pairs of rests are examined many times.

* Time: **O(2^(m+n))** — two calls for each star in the worst case.
* Space: **O(m + n)** — recursion depth.
""",
            code=r"""
class RegularExpressionMatching {
public:
    bool isMatch(const std::string& s, const std::string& p) { return match(s, 0, p, 0); }

private:
    bool match(const std::string& s, int i, const std::string& p, int j) {
        if (j == std::ssize(p)) return i == std::ssize(s);
        bool first = i < std::ssize(s) && (p[j] == '.' || p[j] == s[i]);
        if (j + 1 < std::ssize(p) && p[j + 1] == '*') return match(s, i, p, j + 2) || (first && match(s, i + 1, p, j));
        return first && match(s, i + 1, p, j + 1);
    }
};
""",
            tc='exp',
            sc='n',
            trace=r"""
function run(s, p) {
  let d = 0; const V = (i, j, c) => [A.chars('s', s, { hl: { [i]: c } }), A.chars('p', p, { hl: { [j]: c, ...(p[j + 1] === '*' ? { [j + 1]: c } : {}) } }), A.vars({ depth: d })]; A.step('Compare from the left.', V(-1, -1, '')); const f = (i, j) => { if (j === p.length) { const o = i === s.length; A.step(o ? 'Both are used up: a match.' : `The pattern is used up, but ${s.slice(i)} is left.`, V(i, j, o ? 'ok' : 'bad')); return o; } const m = i < s.length && (p[j] === '.' || p[j] === s[i]); d++; let r; if (p[j + 1] === '*') { A.step(`${p[j]}*: first try to skip it.`, V(i, j, 'cur')); r = f(i, j + 2); if (!r && m) { A.step(`${p[j]}*: use it for ${s[i]}.`, V(i, j, 'ok')); r = f(i + 1, j); } } else { A.step(m ? `${p[j]} matches ${s[i]}.` : `${p[j]} does not match ${i < s.length ? s[i] : 'the end'}.`, V(i, j, m ? 'ok' : 'bad')); r = m && f(i + 1, j + 1); } d--; return r; }; const r = f(0, 0); A.step(r ? 'It matches.' : 'No way leads to a match.', A.text('Result', r, r ? 'ok' : 'bad'));
}
A.scenario('Two stars', 's = "aab", p = "c*a*b"', () => run('aab', 'c*a*b'));
A.scenario('Letter missing at the end', 's = "ab", p = ".*c"', () => run('ab', '.*c'));
""",
        ),
        dict(
            name='Bottom-up DP',
            idea="dp[i][j]: does s[i..] match p[j..]? A 'x*' either matches nothing or eats one matching character and stays.",
            approach=r"""
**Suffix DP.** `dp[i][j]` is true if `s[i..]` matches `p[j..]`; `dp[m][n] = true`. With `first = i < m && (p[j] == s[i] || p[j] == '.')`:
if `p[j+1] == '*'`, `dp[i][j] = dp[i][j+2] || (first && dp[i+1][j])`; otherwise `dp[i][j] = first && dp[i+1][j+1]`.

* Time: **O(m·n)** — each cell once.
* Space: **O(m·n)** — the table.
""",
            code=r"""
class RegularExpressionMatching {
public:
    bool isMatch(const std::string& s, const std::string& p) {
        int m = std::ssize(s), n = std::ssize(p);
        std::vector<std::vector<bool>> dp(m + 1, std::vector<bool>(n + 1));
        dp[m][n] = true;
        for (int i = m; i >= 0; --i) {
            for (int j = n - 1; j >= 0; --j) {
                bool first = i < m && (p[j] == s[i] || p[j] == '.');
                if (j + 1 < n && p[j + 1] == '*') {
                    dp[i][j] = dp[i][j + 2] || (first && dp[i + 1][j]);
                } else {
                    dp[i][j] = first && dp[i + 1][j + 1];
                }
            }
        }
        return dp[0][0];
    }
};
""",
            trace=r"""
function run(s, p) {
  const m = s.length, n = p.length, dp = [...Array(m + 1)].map(() => new Array(n + 1).fill(null));
  dp[m][n] = true;
  const view = (msg, hl) => A.step(msg, A.grid('dp[i][j]: s[i..] matches p[j..]', [[''].concat([...p, '∅'])].concat(dp.map((r, i) => [i < m ? s[i] : '∅'].concat(r.map(v => (v === null ? '' : v ? 'T' : 'F'))))), { hl: Object.entries(hl || {}).map(([k, c]) => { const [i, j] = k.split(',').map(Number); return [`${i + 1},${j + 1}`, c]; }) }));
  view('Fill from the bottom-right. An empty string matches an empty pattern.', { [`${m},${n}`]: 'ok' });
  for (let i = m; i >= 0; i--) { for (let j = n - 1; j >= 0; j--) { const first = i < m && (p[j] === s[i] || p[j] === '.'); if (j + 1 < n && p[j + 1] === '*') dp[i][j] = dp[i][j + 2] || (first && dp[i + 1][j]); else dp[i][j] = first && dp[i + 1][j + 1]; } const hl = {}; dp[i].forEach((v, j) => (hl[`${i},${j}`] = v ? 'ok' : 'dim')); view(`Row ${i}${i < m ? ` (suffix "${s.slice(i)}")` : ' (empty suffix)'}: a pattern piece "x*" can match nothing, or eat one matching character and stay.`, hl); }
  A.step(`dp[0][0] = ${dp[0][0]}.`, A.text('Result', String(dp[0][0]), dp[0][0] ? 'ok' : 'bad'));
}
A.scenario('Stars', 's = "aab", p = "c*a*b"', () => run('aab', 'c*a*b'));
""",
        ),
    ],
)
