"""516. Longest Palindromic Subsequence"""

PROBLEM = dict(
    num=516,
    slug='longest-palindromic-subsequence',
    title='Longest Palindromic Subsequence',
    diff='Medium',
    topic='Multidimensional DP',
    spec=r"""
Return the length of the longest **palindromic subsequence** of `s`.

**Example**
```
"bbbab" → 4 ("bbbb"),   "cbbd" → 2 ("bb")
```

**Constraints**
* `1 <= s.length <= 1000`
""",
    test=r"""
static LongestPalindromicSubsequence solution;

static void lengths(const std::string& s, int expected) { expectEqual(expected, solution.longestPalindromeSubseq(s)); }

TEST(lengthsTable) {
    lengths("bbbab", 4);
    lengths("cbbd", 2);
    lengths("a", 1);
    lengths("character", 5);
}
""",
    versions=[
        dict(
            name='Recursion from both ends',
            idea='Equal ends count together; otherwise, drop one of them.',
            approach=r"""
**Direct translation.** For the part from `i` to `j`: equal ends belong to the palindrome and add 2. If they differ, solve the part without the left or without the right letter. The same parts appear many times.

* Time: **O(2ⁿ)** — two calls per difference.
* Space: **O(n)** — recursion depth.
""",
            code=r"""
class LongestPalindromicSubsequence {
public:
    int longestPalindromeSubseq(const std::string& s) { return longest(s, 0, static_cast<int>(s.size()) - 1); }

private:
    int longest(const std::string& s, int i, int j) {
        if (i > j) return 0;
        if (i == j) return 1;
        if (s[i] == s[j]) return longest(s, i + 1, j - 1) + 2;
        return std::max(longest(s, i + 1, j), longest(s, i, j - 1));
    }
};
""",
            tc='exp',
            sc='n',
            trace=r"""
function run(s) {
  let n = 0; const D = new Set(); A.step('Compare both ends.', A.chars('s', s)); const f = (i, j) => { n++; if (i > j) return 0; const k = s.slice(i, j + 1), old = D.has(`${i},${j}`), e = s[i] === s[j]; D.add(`${i},${j}`); A.step(`${k}: ${i === j ? 'one letter, length 1' : e ? 'equal ends, count 2' : 'different ends, try both sides'}.${old ? ' This part was already solved.' : ''}`, A.chars('s', s, { range: [i, j], hl: { [i]: e ? 'ok' : 'bad', [j]: e ? 'ok' : 'bad' } }), A.vars({ calls: n })); if (i === j) return 1; return e ? f(i + 1, j - 1) + 2 : Math.max(f(i + 1, j), f(i, j - 1)); }; const r = f(0, s.length - 1); A.step(`Length ${r}.`, A.text('Result', r, 'ok'));
}
A.scenario('One foreign letter', '"bbbab"', () => run('bbbab'));
A.scenario('Pair in the middle', '"cbbd"', () => run('cbbd'));
""",
        ),
        dict(
            name='Interval DP',
            idea='Matching ends add 2 to the inner answer; otherwise drop one end.',
            approach=r"""
**Interval DP.** `dp[i][j]` for `s[i..j]`: `dp[i][i] = 1`; equal ends give `dp[i+1][j-1] + 2`; otherwise `max(dp[i+1][j], dp[i][j-1])`.
Fill `i` from right to left.

* Time: **O(n²)** — each interval once.
* Space: **O(n²)** — the table.
""",
            code=r"""
class LongestPalindromicSubsequence {
public:
    int longestPalindromeSubseq(const std::string& s) {
        int n = std::ssize(s);
        std::vector<std::vector<int>> dp(n, std::vector<int>(n));
        for (int i = n - 1; i >= 0; --i) {
            dp[i][i] = 1;
            for (int j = i + 1; j < n; ++j) {
                dp[i][j] = s[i] == s[j] ? dp[i + 1][j - 1] + 2 : std::max(dp[i + 1][j], dp[i][j - 1]);
            }
        }
        return dp[0][n - 1];
    }
};
""",
            trace=r"""
function run(s) {
  const n = s.length, dp = [...Array(n)].map(() => new Array(n).fill(''));
  const g = () => [[''].concat([...s])].concat(dp.map((r, i) => [s[i]].concat(r)));
  for (let i = n - 1; i >= 0; i--) {
    dp[i][i] = 1;
    for (let j = i + 1; j < n; j++) dp[i][j] = s[i] === s[j] ? (dp[i + 1][j - 1] || 0) + 2 : Math.max(dp[i + 1][j], dp[i][j - 1]);
    A.step(`Row ${i}: intervals starting at '${s[i]}'. Equal ends add 2 to the inside; otherwise drop one end.`, A.grid('dp[i][j]', g(), { hl: Object.fromEntries(dp[i].map((v, j) => [`${i + 1},${j + 1}`, v === '' ? '' : j === i ? 'sel' : s[i] === s[j] ? 'ok' : 'cur'])) }));
  }
  A.step(`The longest palindromic subsequence has length ${dp[0][n - 1]}.`, A.text('Result', dp[0][n - 1], 'ok'));
}
A.scenario('bbbab', 's = "bbbab"', () => run('bbbab'));
""",
        ),
    ],
)
