"""712. Minimum ASCII Delete Sum for Two Strings"""

PROBLEM = dict(
    num=712,
    slug='minimum-ascii-delete-sum-for-two-strings',
    title='Minimum ASCII Delete Sum for Two Strings',
    diff='Medium',
    topic='Dynamic Programming',
    spec=r"""
Return the lowest total ASCII value of characters deleted from `s1` and `s2` to make the two strings equal.

**Example**
```
"sea", "eat"      → 231   (delete 's' = 115 and 't' = 116)
"delete", "leet"  → 403
```

**Constraints**
* `1 <= length <= 1000`, lower-case letters
""",
    test=r"""
static MinimumDeleteSum solution;

static void cost(const std::string& a, const std::string& b, int expected) {
    expectEqual(expected, solution.minimumDeleteSum(a, b));
}

TEST(costTable) {
    cost("sea", "eat", 231);
    cost("delete", "leet", 403);
    cost("a", "a", 0);
    cost("a", "b", 195);
}
""",
    versions=[
        dict(
            name='Keep the most valuable common part',
            idea='Maximise what stays instead of minimising what goes.',
            approach=r"""
**Change the question.** The letters that stay form a common subsequence. It stays in both texts, so the cost is the sum of all letters minus twice the value of this subsequence. `keep[i][j]` is its best value for the first `i` and `j` letters.

* Time: **O(m · n)** — one step per pair.
* Space: **O(m · n)** — the table.
""",
            code=r"""
class MinimumDeleteSum {
public:
    int minimumDeleteSum(const std::string& s1, const std::string& s2) {
        int m = std::ssize(s1), n = std::ssize(s2);
        std::vector<std::vector<int>> keep(m + 1, std::vector<int>(n + 1));
        for (int i = 1; i <= m; ++i) {
            for (int j = 1; j <= n; ++j) {
                keep[i][j] = std::max(keep[i - 1][j], keep[i][j - 1]);
                if (s1[i - 1] == s2[j - 1]) keep[i][j] = std::max(keep[i][j], keep[i - 1][j - 1] + s1[i - 1]);
            }
        }
        return std::accumulate(s1.begin(), s1.end(), 0) + std::accumulate(s2.begin(), s2.end(), 0) - 2 * keep[m][n];
    }
};
""",
            tc='n2',
            sc='n2',
            trace=r"""
function run(a, b) {
  const v = c => c.charCodeAt(0), K = Array.from({ length: a.length + 1 }, () => Array(b.length + 1).fill('')); K[0].fill(0); K.forEach(r => (r[0] = 0)); A.step('An empty text has nothing in common.', A.chars('s1', a), A.chars('s2', b), A.grid('keep', K)); for (let i = 1; i <= a.length; i++) for (let j = 1; j <= b.length; j++) { const e = a[i - 1] === b[j - 1], m = Math.max(K[i - 1][j], K[i][j - 1]), d = K[i - 1][j - 1] + v(a[i - 1]); K[i][j] = e ? Math.max(m, d) : m; A.step(e ? `Both have ${a[i - 1]} (${v(a[i - 1])}): ${K[i - 1][j - 1]} + ${v(a[i - 1])} = ${d}.` : `${a[i - 1]} and ${b[j - 1]} are different: take over ${m}.`, A.chars('s1', a, { hl: { [i - 1]: 'cur' } }), A.chars('s2', b, { hl: { [j - 1]: 'cur' } }), A.grid('keep', K, { hl: { ...(e ? { [`${i - 1},${j - 1}`]: 'sel' } : { [`${i - 1},${j}`]: 'sel', [`${i},${j - 1}`]: 'sel' }), [`${i},${j}`]: 'ok' } })); } const s = [...a + b].reduce((x, c) => x + v(c), 0), k = K[a.length][b.length]; A.step(`All letters: ${s}. ${s} - 2 · ${k} = ${s - 2 * k}.`, A.text('Result', s - 2 * k, 'ok'));
}
A.scenario('Three letters each', '"sea" and "eat"', () => run('sea', 'eat'));
A.scenario('Different lengths', '"ab" and "bab"', () => run('ab', 'bab'));
""",
        ),
        dict(
            name='DP over suffixes',
            idea='Edit-distance style DP where deleting a character costs its ASCII code.',
            approach=r"""
**DP.** `dp[i][j]` is the cost to make the prefixes `s1[0..i)` and `s2[0..j)` equal. Equal last characters cost nothing:
`dp[i-1][j-1]`. Otherwise delete one of them: `min(dp[i-1][j] + s1[i-1], dp[i][j-1] + s2[j-1])`. The first row and column delete
everything.

* Time: **O(mn)** — one step for each pair of letters.
* Space: **O(n)** — one row.
""",
            code=r"""
class MinimumDeleteSum {
public:
    int minimumDeleteSum(const std::string& s1, const std::string& s2) {
        int m = std::ssize(s1), n = std::ssize(s2);
        std::vector<int> dp(n + 1);
        for (int j = 1; j <= n; ++j) dp[j] = dp[j - 1] + s2[j - 1];
        for (int i = 1; i <= m; ++i) {
            int diag = dp[0];
            dp[0] += s1[i - 1];
            for (int j = 1; j <= n; ++j) {
                int up = dp[j];
                if (s1[i - 1] == s2[j - 1]) dp[j] = diag;
                else dp[j] = std::min(dp[j] + s1[i - 1], dp[j - 1] + s2[j - 1]);
                diag = up;
            }
        }
        return dp[n];
    }
};
""",
            trace=r"""
function run(a, b) {
  const m = a.length, n = b.length, dp = Array.from({ length: m + 1 }, () => new Array(n + 1).fill(0));
  for (let j = 1; j <= n; j++) dp[0][j] = dp[0][j - 1] + b.charCodeAt(j - 1);
  for (let i = 1; i <= m; i++) dp[i][0] = dp[i - 1][0] + a.charCodeAt(i - 1);
  A.step('dp[i][j]: cheapest deletions to make the first i letters of s1 equal the first j of s2. Edges delete everything.', A.chars('s1', a), A.chars('s2', b), A.grid('dp', dp));
  for (let i = 1; i <= m; i++) {
    const hl = {};
    for (let j = 1; j <= n; j++) { const eq = a[i - 1] === b[j - 1]; dp[i][j] = eq ? dp[i - 1][j - 1] : Math.min(dp[i - 1][j] + a.charCodeAt(i - 1), dp[i][j - 1] + b.charCodeAt(j - 1)); hl[`${i},${j}`] = eq ? 'ok' : 'cur'; }
    A.step(`Row '${a[i - 1]}' (${a.charCodeAt(i - 1)}): matches (green) keep the diagonal; otherwise pay for one deletion.`, A.grid('dp', dp, { hl }));
  }
  A.step(`Minimum delete sum: ${dp[m][n]}.`, A.grid('dp', dp, { hl: { [`${m},${n}`]: 'ok' } }), A.text('Result', dp[m][n], 'ok'));
}
A.scenario('Example', '"sea" and "eat"', () => run('sea', 'eat'));
""",
        ),
    ],
)
