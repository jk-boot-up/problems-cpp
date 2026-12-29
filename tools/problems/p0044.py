"""44. Wildcard Matching"""

PROBLEM = dict(
    num=44,
    slug='wildcard-matching',
    title='Wildcard Matching',
    diff='Hard',
    topic='Multidimensional DP',
    spec=r"""
Implement full-string wildcard matching where `?` matches any single character and `*` matches any sequence (including empty).

**Example**
```
s = "aa", p = "a"    → false
s = "aa", p = "*"    → true
s = "cb", p = "?a"   → false
s = "adceb", p = "*a*b" → true
```

**Constraints**
* `0 <= s.length, p.length <= 2000`
""",
    test=r"""
static WildcardMatching solution;

static void matches(const std::string& s, const std::string& p, bool expected) {
    expectEqual(expected, solution.isMatch(s, p));
}

TEST(matchesTable) {
    matches("aa", "a", false);
    matches("aa", "*", true);
    matches("cb", "?a", false);
    matches("adceb", "*a*b", true);
    matches("acdcb", "a*c?b", false);
    matches("", "*", true);
    matches("abc", "", false);
}
""",
    versions=[
        dict(
            name='DP table',
            idea='dp[i][j]: does s[..i) match p[..j)? A star either matches nothing (left) or one more character (up).',
            approach=r"""
**Prefix DP.** `dp[0][0] = true`; leading stars match the empty string. For a star, `dp[i][j] = dp[i][j-1] || dp[i-1][j]`;
for `?` or an equal letter, `dp[i][j] = dp[i-1][j-1]`.

* Time: **O(m·n)** — each cell once.
* Space: **O(m·n)** — the table.
""",
            code=r"""
class WildcardMatching {
public:
    bool isMatch(const std::string& s, const std::string& p) {
        int m = std::ssize(s), n = std::ssize(p);
        std::vector<std::vector<bool>> dp(m + 1, std::vector<bool>(n + 1));
        dp[0][0] = true;
        for (int j = 1; j <= n && p[j - 1] == '*'; ++j) dp[0][j] = true;
        for (int i = 1; i <= m; ++i) {
            for (int j = 1; j <= n; ++j) {
                char c = p[j - 1];
                if (c == '*') dp[i][j] = dp[i][j - 1] || dp[i - 1][j];
                else dp[i][j] = (c == '?' || c == s[i - 1]) && dp[i - 1][j - 1];
            }
        }
        return dp[m][n];
    }
};
""",
            tc='n2',
            sc='n2',
            trace=r"""
function run(s, p) {
  const m = s.length, n = p.length, dp = [...Array(m + 1)].map(() => new Array(n + 1).fill(false)); dp[0][0] = true;
  for (let j = 1; j <= n && p[j - 1] === '*'; j++) dp[0][j] = true;
  for (let i = 1; i <= m; i++) { for (let j = 1; j <= n; j++) { const c = p[j - 1]; dp[i][j] = c === '*' ? dp[i][j - 1] || dp[i - 1][j] : (c === '?' || c === s[i - 1]) && dp[i - 1][j - 1]; } A.step(`Row ${i} (prefix "${s.slice(0, i)}") filled.`, A.grid('dp', [[''].concat(['∅', ...p])].concat(dp.slice(0, i + 1).map((r, x) => [x ? s[x - 1] : '∅'].concat(r.map(v => (v ? 'T' : 'F'))))))); }
  A.step(`dp[m][n] = ${dp[m][n]}.`, A.text('Result', String(dp[m][n]), dp[m][n] ? 'ok' : 'bad'));
}
A.scenario('Two stars', 's = "adceb", p = "*a*b"', () => run('adceb', '*a*b'));
""",
        ),
        dict(
            name='Greedy with star backtracking',
            idea="Greedy with backtracking to the last '*': let the star absorb one more character whenever a mismatch occurs.",
            approach=r"""
**Greedy.** Walk `i` in `s` and `j` in `p`. On a direct match or `?`, advance both. On `*`, remember its position and the current `i`, and
advance `j` (the star matches nothing for now). On a mismatch after a star, let the star match one more character: `i = ++mark`,
`j = star + 1`. Finally skip trailing stars.

* Time: **O(m·n)** — worst case, though usually close to linear.
* Space: **O(1)** — a few indices.
""",
            code=r"""
class WildcardMatching {
public:
    bool isMatch(const std::string& s, const std::string& p) {
        int i = 0, j = 0, star = -1, mark = 0;
        while (i < std::ssize(s)) {
            if (j < std::ssize(p) && (p[j] == '?' || p[j] == s[i])) {
                ++i;
                ++j;
            } else if (j < std::ssize(p) && p[j] == '*') {
                star = j++;
                mark = i;
            } else if (star >= 0) {
                j = star + 1;
                i = ++mark;
            } else {
                return false;
            }
        }
        while (j < std::ssize(p) && p[j] == '*') ++j;
        return j == std::ssize(p);
    }
};
""",
            trace=r"""
function run(s, p) {
  let i = 0, j = 0, star = -1, mark = 0;
  const view = msg => A.step(msg, A.chars('s', s, { ptr: i < s.length ? [[i, 'i']] : [] , hl: Object.fromEntries([...Array(i).keys()].map(t => [t, 'ok'])) }), A.chars('p', p, { ptr: j < p.length ? [[j, 'j']] : [], hl: star >= 0 ? { [star]: 'alt' } : {} }), A.vars({ star: star < 0 ? '-' : star, mark }));
  view('Match greedily. Remember the last star so it can absorb more characters if needed.');
  while (i < s.length) {
    if (j < p.length && (p[j] === '?' || p[j] === s[i])) { i++; j++; view('Characters match (or ?). Advance both.'); }
    else if (j < p.length && p[j] === '*') { star = j++; mark = i; view('A star: first try matching nothing. Remember this position.'); }
    else if (star >= 0) { j = star + 1; i = ++mark; view('Mismatch: let the last star absorb one more character and retry.'); }
    else { view('Mismatch with no star to fall back on.'); A.step('No match.', A.text('Result', 'false', 'bad')); return; }
  }
  while (j < p.length && p[j] === '*') j++;
  const ok = j === p.length;
  A.step(ok ? 's is used up and only stars remained in p.' : 'Pattern characters remain unmatched.', A.text('Result', String(ok), ok ? 'ok' : 'bad'));
}
A.scenario('Two stars', 's = "adceb", p = "*a*b"', () => run('adceb', '*a*b'));
""",
        ),
    ],
)
