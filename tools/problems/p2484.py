"""2484. Count Palindromic Subsequences"""

PROBLEM = dict(
    num=2484,
    slug='count-palindromic-subsequences',
    title='Count Palindromic Subsequences',
    diff='Hard',
    topic='Multidimensional DP',
    spec=r"""
Given a string of digits `s`, return the number of its palindromic subsequences of length 5, modulo `10^9 + 7`. Different positions count separately.

**Example**
```
"103301"      → 2
"0000000"     → 21
"9999900000"  → 2
```

**Constraints**
* `1 <= s.length <= 10^4`
""",
    test=r"""
static CountPalindromicSubsequences solution;

TEST(examples) {
    expectEqual(2, solution.countPalindromes("103301"));
    expectEqual(21, solution.countPalindromes("0000000"));
    expectEqual(2, solution.countPalindromes("9999900000"));
    expectEqual(0, solution.countPalindromes("1234"));
    expectEqual(1, solution.countPalindromes("12321"));
}
""",
    versions=[
        dict(
            name='Range DP by palindrome length',
            idea='Count palindromes of length 1, 3 and 5 inside every range.',
            approach=r"""
**Ends must match.** For a target length, `f(len, i, j)` counts palindromic subsequences of that length in `s[i..j]`. Leave out one end or the other, subtract what was counted twice, and if the ends are equal, add those of length `len - 2` in between.

* Time: **O(n²)** — with the fixed number of lengths; every range once for each.
* Space: **O(n²)** — the tables.
""",
            code=r"""
class CountPalindromicSubsequences {
public:
    int countPalindromes(const std::string& s) {
        int n = std::ssize(s);
        long long mod = 1'000'000'007;
        std::vector<std::vector<long long>> inner(
            n + 2, std::vector<long long>(n + 2));  // palindromes of the previous length in s[i..j], 1-based
        for (int i = 1; i <= n; ++i)
            for (int j = i; j <= n; ++j) inner[i][j] = j - i + 1;
        for (int length = 3; length <= 5; length += 2) {
            std::vector<std::vector<long long>> next(n + 2, std::vector<long long>(n + 2));
            for (int i = n; i >= 1; --i) {
                for (int j = i + 1; j <= n; ++j) {
                    next[i][j] = next[i + 1][j] + next[i][j - 1] - next[i + 1][j - 1];
                    if (s[i - 1] == s[j - 1]) next[i][j] += inner[i + 1][j - 1];
                    next[i][j] = (next[i][j] % mod + mod) % mod;
                }
            }
            inner = std::move(next);
        }
        return static_cast<int>(inner[1][n]);
    }
};
""",
            tc='n2',
            sc='n2',
            trace=r"""
function run(s) {
  const n = s.length; let f = s.split('').map((_, i) => s.split('').map((_, j) => (j >= i ? j - i + 1 : 0))); A.step('Length 1: a range of m characters has m of them.', A.chars('s', s), A.grid('length 1 in i..j', f));
  for (const L of [3, 5]) { const g = f.map(r => r.map(() => 0)), G = (a, i, j) => (i <= j && a[i] ? a[i][j] || 0 : 0); for (let i = n - 1; i >= 0; i--) { const hl = {}; for (let j = i + 1; j < n; j++) { g[i][j] = G(g, i + 1, j) + G(g, i, j - 1) - G(g, i + 1, j - 1); if (s[i] === s[j]) { const x = G(f, i + 1, j - 1); g[i][j] += x; if (x) hl[`${i},${j}`] = 'ok'; } } if (Object.keys(hl).length || i === 0) A.step(`Length ${L}, ranges starting at ${i} ('${s[i]}'): ${Object.keys(hl).length ? 'green cells have equal ends and add the inner count' : 'no new equal ends'}.`, A.chars('s', s, { hl: { [i]: 'cur' } }), A.grid(`length ${L} in i..j`, g, { hl })); } f = g; }
  A.step(`Whole string: ${f[0][n - 1]}.`, A.text('Result', f[0][n - 1], 'ok'));
}
A.scenario('Two palindromes', '"103301"', () => run('103301'));
""",
        ),
        dict(
            name='Pairs before and after the middle',
            idea='A palindrome of length 5 is a pair, any middle digit, and the same pair mirrored; count the pairs on both sides.',
            approach=r"""
**Fix the middle.** `before[a][b]` counts subsequences `a, b` left of the middle, and `after[b][a]` counts `b, a` right of it. The palindrome `a b x b a` with this middle contributes `before[a][b] * after[b][a]`. Moving the middle by one character
updates both tables with ten steps each.

* Time: **O(100 · n)** — 100 pairs per position.
* Space: **O(100)** — two 10 × 10 tables.
""",
            code=r"""
class CountPalindromicSubsequences {
public:
    int countPalindromes(const std::string& s) {
        long long mod = 1'000'000'007, total = 0;
        std::vector<std::vector<long long>> before(10, std::vector<long long>(10));
        std::vector<std::vector<long long>> after(10, std::vector<long long>(10));
        std::vector<long long> left(10);
        std::vector<long long> right(10);
        for (int i = std::ssize(s) - 1; i >= 0; --i) {
            int d = s[i] - '0';
            for (int e = 0; e < 10; ++e) after[d][e] += right[e];
            ++right[d];
        }
        for (char ch : s) {
            int d = ch - '0';
            --right[d];
            for (int e = 0; e < 10; ++e) after[d][e] -= right[e];
            for (int a = 0; a < 10; ++a)
                for (int b = 0; b < 10; ++b) total = (total + before[a][b] * after[b][a] % mod) % mod;
            for (int e = 0; e < 10; ++e) before[e][d] += left[e];
            ++left[d];
        }
        return static_cast<int>(total);
    }
};
""",
            trace=r"""
function run(s) {
  let t = 0; const pairs = u => { const m = {}; for (let i = 0; i < u.length; i++) for (let j = i + 1; j < u.length; j++) m[u[i] + u[j]] = (m[u[i] + u[j]] || 0) + 1; return m; }; A.step('Choose each position as the middle. Count pairs before it and mirrored pairs after it.', A.chars('s', s));
  for (let i = 0; i < s.length; i++) { const b = pairs(s.slice(0, i)), a = pairs(s.slice(i + 1)), g = []; let add = 0; for (const p in b) { const q = p[1] + p[0]; if (a[q]) { add += b[p] * a[q]; g.push(`${p}…${q}: ${b[p]} × ${a[q]}`); } } t += add; A.step(`Middle '${s[i]}': ${g.length ? g.join(', ') : 'no matching pairs'}.`, A.chars('s', s, { hl: { [i]: 'cur' } }), A.map('pairs before', b), A.map('pairs after', a), A.vars({ total: t })); }
  A.step(`Total: ${t}.`, A.text('Result', t, 'ok'));
}
A.scenario('Two palindromes', '"103301"', () => run('103301'));
A.scenario('Only zeros', '"0000000"', () => run('0000000'));
""",
        ),
    ],
)
