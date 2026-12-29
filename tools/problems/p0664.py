"""664. Strange Printer"""

PROBLEM = dict(
    num=664,
    slug='strange-printer',
    title='Strange Printer',
    diff='Hard',
    topic='Multidimensional DP',
    spec=r"""
A printer can print a run of one character per turn, anywhere, over what is already there. Return the minimum number of turns to print `s`.

**Example**
```
"aaabbb" → 2
"aba"    → 2
```

**Constraints**
* `1 <= s.length <= 100`
""",
    test=r"""
static StrangePrinter solution;

TEST(examples) {
    expectEqual(2, solution.strangePrinter("aaabbb"));
    expectEqual(2, solution.strangePrinter("aba"));
    expectEqual(3, solution.strangePrinter("abcba"));
    expectEqual(1, solution.strangePrinter("zzzz"));
    expectEqual(5, solution.strangePrinter("abcabc"));
}
""",
    versions=[
        dict(
            name='Recursion without a table',
            idea='The same choice, solved again for every interval that comes up.',
            approach=r"""
**Plain recursion.** The cost of an interval is the best over printing the first letter alone or sharing with any equal letter. The same intervals are computed many times.

* Time: **O(3^n)** — two smaller intervals for every split point.
* Space: **O(n)** — recursion depth.
""",
            code=r"""
class StrangePrinter {
public:
    int strangePrinter(const std::string& s) {
        if (s.empty()) return 0;
        int best = 1 + strangePrinter(s.substr(1));
        for (int k = 1; k < std::ssize(s); ++k)
            if (s[k] == s[0]) best = std::min(best, strangePrinter(s.substr(0, k)) + strangePrinter(s.substr(k + 1)));
        return best;
    }
};
""",
            tc='exp',
            sc='n',
            trace=r"""
function run(s) {
  let c = 0; A.step('Solve the whole word from its parts.', A.chars('s', s)); const f = t => { c++; if (!t) return 0; let b = 1 + f(t.slice(1)); for (let k = 1; k < t.length; k++) if (t[k] === t[0]) b = Math.min(b, f(t.slice(0, k)) + f(t.slice(k + 1))); A.step(`"${t}" takes ${b}.`, A.chars('part', t, { hl: { 0: 'cur' } }), A.vars({ calls: c })); return b; };
  const r = f(s); A.step(`${r} turns, after ${c} calls. Several parts were solved more than once.`, A.text('Result', r, 'ok'));
}
A.scenario('Print over the middle', '"abab"', () => run('abab'));
""",
        ),
        dict(
            name='Interval DP',
            idea='Print the first letter together with a later equal letter, and it costs nothing extra.',
            approach=r"""
**Share a turn.** `dp[i][j]` is the fewest turns for `s[i..j]`. Printing `s[i]` on its own costs `1 + dp[i+1][j]`. If `s[k] == s[i]`, the turn that prints `s[k]` can start at `i`, so the cost is `dp[i][k-1] + dp[k+1][j]`: position `k` comes for free with the turn of `i`.

* Time: **O(n³)** — all intervals and split points.
* Space: **O(n²)** — the table.
""",
            code=r"""
class StrangePrinter {
public:
    int strangePrinter(const std::string& s) {
        int n = std::ssize(s);
        std::vector<std::vector<int>> dp(n + 1, std::vector<int>(n + 1));  // dp[i][j]: turns for s[i, j)
        for (int i = n - 1; i >= 0; --i) {
            for (int j = i + 1; j <= n; ++j) {
                dp[i][j] = 1 + dp[i + 1][j];
                for (int k = i + 1; k < j; ++k)
                    if (s[k] == s[i]) dp[i][j] = std::min(dp[i][j], dp[i][k] + dp[k + 1][j]);
            }
        }
        return dp[0][n];
    }
};
""",
            trace=r"""
function run(s) {
  const n = s.length, d = Array.from({ length: n + 1 }, () => new Array(n + 1).fill(0)), V = () => A.grid('turns for i..j', d.slice(0, n).map((r, i) => r.slice(1).map((x, j) => (j >= i ? x || '' : '')))); A.step('Solve short pieces first.', A.chars('s', s), V());
  for (let i = n - 1; i >= 0; i--) for (let j = i + 1; j <= n; j++) { d[i][j] = 1 + d[i + 1][j]; let w = -1; for (let k = i + 1; k < j; k++) if (s[k] === s[i] && d[i][k] + d[k + 1][j] < d[i][j]) { d[i][j] = d[i][k] + d[k + 1][j]; w = k; } A.step(`"${s.slice(i, j)}": ${w >= 0 ? `'${s[i]}' shares its turn with position ${w}: ${d[i][w]} + ${d[w + 1][j]} = ${d[i][j]}` : `print '${s[i]}' on its own: ${d[i][j]}`}.`, A.chars('s', s, { range: [i, j - 1], hl: { [i]: 'cur', ...(w >= 0 ? { [w]: 'ok' } : {}) } }), V()); }
  A.step(`"${s}" takes ${d[0][n]} turns.`, A.text('Result', d[0][n], 'ok'));
}
A.scenario('Print over the middle', '"abcba"', () => run('abcba'));
A.scenario('Two blocks', '"aabb"', () => run('aabb'));
""",
        ),
    ],
)
