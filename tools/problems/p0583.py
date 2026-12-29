"""583. Delete Operation for Two Strings"""

PROBLEM = dict(
    num=583,
    slug='delete-operation-for-two-strings',
    title='Delete Operation for Two Strings',
    diff='Medium',
    topic='Dynamic Programming',
    spec=r"""
Return the minimum number of single-character deletions (from either string) needed to make `word1` and `word2` equal.

**Example**
```
"sea", "eat"       → 2   (delete 's' and 't')
"leetcode", "etco" → 4
```

**Constraints**
* `1 <= length <= 500`, lower-case letters
""",
    test=r"""
static DeleteOperationTwoStrings solution;

static void deletions(const std::string& a, const std::string& b, int expected) {
    expectEqual(expected, solution.minDistance(a, b));
}

TEST(deletionsTable) {
    deletions("sea", "eat", 2);
    deletions("leetcode", "etco", 4);
    deletions("a", "a", 0);
    deletions("abc", "def", 6);
    deletions("abcde", "ace", 2);
}
""",
    versions=[
        dict(
            name='Table of deletions',
            idea='Store the number of deletions for each pair of beginnings.',
            approach=r"""
**Like the edit distance.** Equal last letters cost nothing. Otherwise, delete the last letter of one of the words, whichever is better. A beginning compared with the empty word loses all of its letters.

* Time: **O(m · n)** — one step per pair.
* Space: **O(m · n)** — the table.
""",
            code=r"""
class DeleteOperationTwoStrings {
public:
    int minDistance(const std::string& word1, const std::string& word2) {
        int m = std::ssize(word1), n = std::ssize(word2);
        std::vector<std::vector<int>> deletions(m + 1, std::vector<int>(n + 1));
        for (int i = 0; i <= m; ++i) {
            for (int j = 0; j <= n; ++j) {
                if (i == 0 || j == 0) deletions[i][j] = i + j;
                else if (word1[i - 1] == word2[j - 1]) deletions[i][j] = deletions[i - 1][j - 1];
                else deletions[i][j] = 1 + std::min(deletions[i - 1][j], deletions[i][j - 1]);
            }
        }
        return deletions[m][n];
    }
};
""",
            tc='n2',
            sc='n2',
            trace=r"""
function run(a, b) {
  const D = [...Array(a.length + 1).keys()].map(i => [...Array(b.length + 1).keys()].map(j => (i && j ? '' : i + j))); A.step('Compared with the empty word, all letters are deleted.', A.chars('word1', a), A.chars('word2', b), A.grid('deletions', D)); for (let i = 1; i <= a.length; i++) for (let j = 1; j <= b.length; j++) { const e = a[i - 1] === b[j - 1]; D[i][j] = e ? D[i - 1][j - 1] : 1 + Math.min(D[i - 1][j], D[i][j - 1]); A.step(e ? `${a[i - 1]} = ${b[j - 1]}: take ${D[i][j]} from the diagonal.` : `${a[i - 1]} and ${b[j - 1]}: delete one of them, ${D[i][j]}.`, A.chars('word1', a, { hl: { [i - 1]: 'cur' } }), A.chars('word2', b, { hl: { [j - 1]: 'cur' } }), A.grid('deletions', D, { hl: { ...(e ? { [`${i - 1},${j - 1}`]: 'sel' } : { [`${i - 1},${j}`]: 'sel', [`${i},${j - 1}`]: 'sel' }), [`${i},${j}`]: 'ok' } })); } const r = D[a.length][b.length]; A.step(`${r}.`, A.text('Result', r, 'ok'));
}
A.scenario('Common part "ea"', '"sea" and "eat"', () => run('sea', 'eat'));
A.scenario('Letters inside', '"abcde" and "ace"', () => run('abcde', 'ace'));
""",
        ),
        dict(
            name='Longest common subsequence',
            idea='Keep the longest common subsequence and delete everything else.',
            approach=r"""
**LCS.** What survives in both strings is a common subsequence; to delete as little as possible, keep the longest one. Compute the LCS
length with the standard table (`dp[i][j] = dp[i-1][j-1] + 1` on a match, else the max of the two neighbours) using one row. Answer:
`m + n - 2 · LCS`.

* Time: **O(mn)** — one step for each pair of letters.
* Space: **O(n)** — one row.
""",
            code=r"""
class DeleteOperationTwoStrings {
public:
    int minDistance(const std::string& word1, const std::string& word2) {
        int m = std::ssize(word1), n = std::ssize(word2);
        std::vector<int> dp(n + 1);
        for (int i = 1; i <= m; ++i) {
            int diag = 0;
            for (int j = 1; j <= n; ++j) {
                int up = dp[j];
                dp[j] = word1[i - 1] == word2[j - 1] ? diag + 1 : std::max(dp[j], dp[j - 1]);
                diag = up;
            }
        }
        return m + n - 2 * dp[n];
    }
};
""",
            trace=r"""
function run(a, b) {
  const m = a.length, n = b.length, dp = Array.from({ length: m + 1 }, () => new Array(n + 1).fill(0));
  A.step('dp[i][j] = length of the longest common subsequence of the first i letters of word1 and the first j of word2.', A.chars('word1', a), A.chars('word2', b), A.grid('dp', dp));
  for (let i = 1; i <= m; i++) {
    const hl = {};
    for (let j = 1; j <= n; j++) { const match = a[i - 1] === b[j - 1]; dp[i][j] = match ? dp[i - 1][j - 1] + 1 : Math.max(dp[i - 1][j], dp[i][j - 1]); hl[`${i},${j}`] = match ? 'ok' : 'cur'; }
    A.step(`Row ${i} ('${a[i - 1]}'): green cells are matches, which extend the diagonal by one.`, A.grid('dp', dp, { hl }));
  }
  const l = dp[m][n];
  A.step(`The LCS has length ${l}. Delete everything else: ${m} + ${n} − 2 × ${l} = ${m + n - 2 * l}.`, A.grid('dp', dp, { hl: { [`${m},${n}`]: 'ok' } }), A.text('Result', m + n - 2 * l, 'ok'));
}
A.scenario('Example', '"sea" and "eat"', () => run('sea', 'eat'));
""",
        ),
    ],
)
