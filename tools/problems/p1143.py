"""1143. Longest Common Subsequence"""

PROBLEM = dict(
    num=1143,
    slug='longest-common-subsequence',
    title='Longest Common Subsequence',
    diff='Medium',
    topic='Multidimensional DP',
    spec=r"""
Return the length of the longest **common subsequence** of `text1` and `text2` (0 if none).

**Example**
```
"abcde", "ace" → 3,   "abc", "abc" → 3,   "abc", "def" → 0
```

**Constraints**
* `1 <= text1.length, text2.length <= 1000`
""",
    test=r"""
static LongestCommonSubsequence solution;

static void lengths(const std::string& a, const std::string& b, int expected) {
    expectEqual(expected, solution.longestCommonSubsequence(a, b));
}

TEST(lengthsTable) {
    lengths("abcde", "ace", 3);
    lengths("abc", "abc", 3);
    lengths("abc", "def", 0);
    lengths("bsbininm", "jmjkbkjkv", 1);
}
""",
    versions=[
        dict(
            name='Recursion',
            idea='Compare the last characters; if they differ, drop one of them.',
            approach=r"""
**Direct translation.** Equal ends belong to the common subsequence. Otherwise, leave out the end of the first or of the second text and take the better result. The same pairs of prefixes are solved many times.

* Time: **O(2^(m+n))** — two calls per difference.
* Space: **O(m + n)** — recursion depth.
""",
            code=r"""
class LongestCommonSubsequence {
public:
    int longestCommonSubsequence(const std::string& text1, const std::string& text2) {
        return longest(text1, static_cast<int>(text1.size()), text2, static_cast<int>(text2.size()));
    }

private:
    int longest(const std::string& a, int i, const std::string& b, int j) {
        if (i == 0 || j == 0) return 0;
        if (a[i - 1] == b[j - 1]) return longest(a, i - 1, b, j - 1) + 1;
        return std::max(longest(a, i - 1, b, j), longest(a, i, b, j - 1));
    }
};
""",
            tc='exp',
            sc='n',
            trace=r"""
function run(a, b) {
  let n = 0; const S = {}; A.step('Compare the ends of both texts.', A.chars('text1', a), A.chars('text2', b)); const f = (i, j) => { n++; const k = `${a.slice(0, i) || '""'} and ${b.slice(0, j) || '""'}`, V = c => [A.chars('text1', a, { range: i ? [0, i - 1] : [-1, -1], hl: { [i - 1]: c } }), A.chars('text2', b, { range: j ? [0, j - 1] : [-1, -1], hl: { [j - 1]: c } }), A.vars({ calls: n })]; const old = S[k]; S[k] = 1; if (!i || !j) { A.step(`${k}: 0.`, V('sel')); return 0; } const e = a[i - 1] === b[j - 1]; A.step(`${k}: ${e ? 'equal ends, count 1' : 'different ends, try both sides'}.${old ? ' This was already solved before.' : ''}`, V(e ? 'ok' : 'bad')); return e ? f(i - 1, j - 1) + 1 : Math.max(f(i - 1, j), f(i, j - 1)); }; const r = f(a.length, b.length); A.step(`Length ${r}.`, A.text('Result', r, 'ok'));
}
A.scenario('Two common letters', 'abcd and cbd', () => run('abcd', 'cbd'));
A.scenario('Nothing in common', 'abc and de', () => run('abc', 'de'));
""",
        ),
        dict(
            name='2D DP table',
            idea='If the last letters match they extend the LCS of the shorter prefixes; otherwise drop one letter from either string.',
            approach=r"""
**Prefix DP.** `dp[i][j]` is the LCS of `text1[..i)` and `text2[..j)`. Equal last letters: `dp[i-1][j-1] + 1`; otherwise
`max(dp[i-1][j], dp[i][j-1])`.

* Time: **O(m·n)** — each cell once.
* Space: **O(m·n)** — the table.
""",
            code=r"""
class LongestCommonSubsequence {
public:
    int longestCommonSubsequence(const std::string& text1, const std::string& text2) {
        int m = std::ssize(text1), n = std::ssize(text2);
        std::vector<std::vector<int>> dp(m + 1, std::vector<int>(n + 1));
        for (int i = 1; i <= m; ++i) {
            for (int j = 1; j <= n; ++j) {
                dp[i][j] = text1[i - 1] == text2[j - 1] ? dp[i - 1][j - 1] + 1 : std::max(dp[i - 1][j], dp[i][j - 1]);
            }
        }
        return dp[m][n];
    }
};
""",
            trace=r"""
function run(a, b) {
  const m = a.length, n = b.length, dp = [...Array(m + 1)].map(() => new Array(n + 1).fill(0));
  const g = () => [[''].concat(['∅', ...b])].concat(dp.map((r, i) => [i ? a[i - 1] : '∅'].concat(r)));
  for (let i = 1; i <= m; i++) for (let j = 1; j <= n; j++) {
    const eq = a[i - 1] === b[j - 1];
    dp[i][j] = eq ? dp[i - 1][j - 1] + 1 : Math.max(dp[i - 1][j], dp[i][j - 1]);
    A.step(eq ? `'${a[i - 1]}' = '${b[j - 1]}': extend the diagonal, ${dp[i][j]}.` : `'${a[i - 1]}' ≠ '${b[j - 1]}': take the better of above and left, ${dp[i][j]}.`, A.grid('dp', g(), { hl: { [`${i + 1},${j + 1}`]: eq ? 'ok' : 'cur', ...(eq ? { [`${i},${j}`]: 'sel' } : { [`${i},${j + 1}`]: 'sel', [`${i + 1},${j}`]: 'sel' }) } }));
  }
  A.step(`The LCS has length ${dp[m][n]}.`, A.text('Result', dp[m][n], 'ok'));
}
A.scenario('abcde vs ace', 'text1 = "abcde", text2 = "ace"', () => run('abcde', 'ace'));
""",
        ),
    ],
)
