"""1312. Minimum Insertion Steps to Make a String Palindrome"""

PROBLEM = dict(
    num=1312,
    slug='minimum-insertion-steps-to-make-a-string-palindrome',
    title='Minimum Insertion Steps to Make a String Palindrome',
    diff='Hard',
    topic='Multidimensional DP',
    spec=r"""
In one step, insert any character at any position. Return the fewest steps to make `s` a palindrome.

**Example**
```
"zzazz"    → 0
"mbadm"    → 2
"leetcode" → 5
```

**Constraints**
* `1 <= s.length <= 500`
""",
    test=r"""
static PalindromeInsertions solution;

TEST(examples) {
    expectEqual(0, solution.minInsertions("zzazz"));
    expectEqual(2, solution.minInsertions("mbadm"));
    expectEqual(5, solution.minInsertions("leetcode"));
    expectEqual(0, solution.minInsertions("a"));
}
""",
    versions=[
        dict(
            name='Longest common subsequence with the reverse',
            idea='What is common to s and its reverse is the longest palindrome inside; all other characters need a partner.',
            approach=r"""
**Known problem.** The longest palindromic subsequence of `s` is the longest common subsequence of `s` and its reverse. Each of the other `n - length` characters needs one insertion.

* Time: **O(n²)** — the table.
* Space: **O(n²)** — the full table.
""",
            code=r"""
class PalindromeInsertions {
public:
    int minInsertions(const std::string& s) {
        int n = std::ssize(s);
        std::vector<std::vector<int>> common(n + 1, std::vector<int>(n + 1));
        for (int i = 1; i <= n; ++i) {
            for (int j = 1; j <= n; ++j) {
                if (s[i - 1] == s[n - j]) common[i][j] = common[i - 1][j - 1] + 1;
                else common[i][j] = std::max(common[i - 1][j], common[i][j - 1]);
            }
        }
        return n - common[n][n];
    }
};
""",
            tc='n2',
            sc='n2',
            trace=r"""
function run(s) {
  const n = s.length, t = [...s].reverse().join(''), C = [...Array(n + 1)].map(() => new Array(n + 1).fill(0)); A.step('Compare s with its reverse.', A.chars('s', s), A.chars('reverse', t)); for (let i = 1; i <= n; i++) { const h = {}; for (let j = 1; j <= n; j++) { if (s[i - 1] === t[j - 1]) { C[i][j] = C[i - 1][j - 1] + 1; h[`${i},${j}`] = 'ok'; } else C[i][j] = Math.max(C[i - 1][j], C[i][j - 1]); } A.step(`Row for ${s[i - 1]}: ${Object.keys(h).length} equal character${Object.keys(h).length === 1 ? '' : 's'} in the reverse.`, A.chars('s', s, { hl: { [i - 1]: 'cur' } }), A.grid('common length', C, { hl: h })); } A.step(`Longest palindrome inside: ${C[n][n]}. ${n} − ${C[n][n]} = ${n - C[n][n]} insertions.`, A.text('Result', n - C[n][n], 'ok'));
}
A.scenario('Two insertions', '"mbadm"', () => run('mbadm'));
""",
        ),
        dict(
            name='Interval DP in one row',
            idea='Equal ends need nothing; otherwise insert a partner for one of the two ends.',
            approach=r"""
**Substrings.** `steps(i, j)` is the result for `s[i..j]`. If both ends are equal, it is `steps(i + 1, j - 1)`; otherwise `1 + min(steps(i + 1, j), steps(i, j - 1))`. Going through `i` from the end, one row and the old diagonal value are enough.

* Time: **O(n²)** — all substrings.
* Space: **O(n)** — one row.
""",
            code=r"""
class PalindromeInsertions {
public:
    int minInsertions(const std::string& s) {
        int n = std::ssize(s);
        std::vector<int> steps(n);
        for (int i = n - 1; i >= 0; --i) {
            int diagonal = 0;  // steps(i + 1, j - 1)
            for (int j = i + 1; j < n; ++j) {
                int old = steps[j];
                steps[j] = s[i] == s[j] ? diagonal : 1 + std::min(old, steps[j - 1]);
                diagonal = old;
            }
        }
        return steps[n - 1];
    }
};
""",
            trace=r"""
function run(s) {
  const n = s.length, r = new Array(n).fill(0); A.step('Start with the last character. Entry j is the result for the substring from i to j.', A.chars('s', s), A.arr('steps', r)); for (let i = n - 1; i >= 0; i--) { let d = 0; const h = {}, q = []; for (let j = i + 1; j < n; j++) { const o = r[j], e = s[i] === s[j]; if (e) q.push(s.slice(i, j + 1)); r[j] = e ? d : 1 + Math.min(o, r[j - 1]); h[j] = e ? 'ok' : 'cur'; d = o; } if (i < n - 1) A.step(`Start ${i} (${s[i]}): ${q.length ? `equal ends in ${q.join(', ')}` : 'no equal end'}.`, A.chars('s', s, { hl: { [i]: 'cur' } }), A.arr('steps', r, { hl: h, range: [i, n - 1] })); } A.step(`${r[n - 1]} step${r[n - 1] === 1 ? '' : 's'} for the whole string.`, A.arr('steps', r, { hl: { [n - 1]: 'ok' } }), A.text('Result', r[n - 1], 'ok'));
}
A.scenario('Two insertions', '"mbadm"', () => run('mbadm'));
A.scenario('A longer word', '"leetcode"', () => run('leetcode'));
""",
        ),
    ],
)
