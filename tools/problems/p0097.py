"""97. Interleaving String"""

PROBLEM = dict(
    num=97,
    slug='interleaving-string',
    title='Interleaving String',
    diff='Medium',
    topic='Multidimensional DP',
    spec=r"""
Return `true` if `s3` is formed by **interleaving** `s1` and `s2`: splitting both into pieces and alternating them, keeping each
string's characters in order.

**Example**
```
s1 = "aabcc", s2 = "dbbca", s3 = "aadbbcbcac" → true
s1 = "aabcc", s2 = "dbbca", s3 = "aadbbbaccc" → false
s1 = "",      s2 = "",      s3 = ""           → true
```

**Constraints**
* `0 <= s1.length, s2.length <= 100`; `0 <= s3.length <= 200`

**Follow-up:** O(s2.length) extra memory.
""",
    test=r"""
static InterleavingString solution;

TEST(examples) {
    expectTrue(solution.isInterleave("aabcc", "dbbca", "aadbbcbcac"));
    expectFalse(solution.isInterleave("aabcc", "dbbca", "aadbbbaccc"));
    expectTrue(solution.isInterleave("", "", ""));
}

TEST(lengthMismatch) { expectFalse(solution.isInterleave("a", "b", "a")); }
""",
    versions=[
        dict(
            name='2D DP table',
            idea='The same recurrence, keeping the whole (m + 1) × (n + 1) table.',
            approach=r"""
**Full grid.** Same transitions as the rolling version, but every cell is kept.

* Time: **O(m·n)** — every cell once.
* Space: **O(m·n)** — the table.
""",
            code=r"""
class InterleavingString {
public:
    bool isInterleave(const std::string& s1, const std::string& s2, const std::string& s3) {
        int m = std::ssize(s1), n = std::ssize(s2);
        if (m + n != std::ssize(s3)) return false;
        std::vector<std::vector<bool>> ok(m + 1, std::vector<bool>(n + 1));
        ok[0][0] = true;
        for (int i = 0; i <= m; ++i) {
            for (int j = 0; j <= n; ++j) {
                if (i > 0 && ok[i - 1][j] && s1[i - 1] == s3[i + j - 1]) ok[i][j] = true;
                if (j > 0 && ok[i][j - 1] && s2[j - 1] == s3[i + j - 1]) ok[i][j] = true;
            }
        }
        return ok[m][n];
    }
};
""",
            tc='n2',
            sc='n2',
            trace=r"""
const dpGrid = (label, dp, hl, rowHead, colHead) => {
  const g = [[''].concat(colHead)].concat(dp.map((r, i) => [rowHead[i]].concat(r.map(v => (v === Infinity ? '∞' : v === null || v === undefined ? '' : v === true ? 'T' : v === false ? 'F' : v)))));
  const o = []; Object.entries(hl || {}).forEach(([k, c]) => { const [i, j] = k.split(',').map(Number); o.push([`${i + 1},${j + 1}`, c]); });
  for (let j = 0; j <= colHead.length; j++) o.push([`0,${j}`, 'dim']); for (let i = 1; i <= rowHead.length; i++) o.push([`${i},0`, 'dim']);
  return A.grid(label, g, { hl: o });
};

function run(s1, s2, s3) {
  const m = s1.length, n = s2.length, ok = [...Array(m + 1)].map(() => new Array(n + 1).fill(false)); ok[0][0] = true;
  for (let i = 0; i <= m; i++) { for (let j = 0; j <= n; j++) { if (i && ok[i - 1][j] && s1[i - 1] === s3[i + j - 1]) ok[i][j] = true; if (j && ok[i][j - 1] && s2[j - 1] === s3[i + j - 1]) ok[i][j] = true; } A.step(`Row ${i} filled.`, dpGrid('ok', ok, Object.fromEntries(ok[i].map((v, j) => [`${i},${j}`, v ? 'ok' : 'dim'])), ['∅', ...s1], ['∅', ...s2])); }
  A.step(`Answer: ${ok[m][n]}.`, A.text('Result', String(ok[m][n]), ok[m][n] ? 'ok' : 'bad'));
}
A.scenario('Interleaves', 's1 = "aab", s2 = "db", s3 = "adabb"', () => run('aab', 'db', 'adabb'));
""",
        ),
        dict(
            name='1D DP',
            idea='ok[i][j]: the first i chars of s1 and j chars of s2 can form the first i + j chars of s3.',
            approach=r"""
**Grid of prefixes.** `ok[i][j]` is true when `s3[0..i+j)` interleaves `s1[0..i)` and `s2[0..j)`: either `ok[i-1][j]` and
`s1[i-1] == s3[i+j-1]`, or `ok[i][j-1]` and `s2[j-1] == s3[i+j-1]`. Keep one row of the grid.

* Time: **O(m·n)** — every cell once.
* Space: **O(n)** — one row (n = s2.length).
""",
            code=r"""
class InterleavingString {
public:
    bool isInterleave(const std::string& s1, const std::string& s2, const std::string& s3) {
        int m = std::ssize(s1), n = std::ssize(s2);
        if (m + n != std::ssize(s3)) return false;
        std::vector<bool> ok(n + 1);
        for (int i = 0; i <= m; ++i) {
            for (int j = 0; j <= n; ++j) {
                if (i == 0 && j == 0) ok[j] = true;
                else {
                    bool fromS1 = i > 0 && ok[j] && s1[i - 1] == s3[i + j - 1];
                    bool fromS2 = j > 0 && ok[j - 1] && s2[j - 1] == s3[i + j - 1];
                    ok[j] = fromS1 || fromS2;
                }
            }
        }
        return ok[n];
    }
};
""",
            trace=r"""
const dpGrid = (label, dp, hl, rowHead, colHead) => {
  const g = [[''].concat(colHead)].concat(dp.map((r, i) => [rowHead[i]].concat(r.map(v => (v === Infinity ? '∞' : v === null || v === undefined ? '' : v === true ? 'T' : v === false ? 'F' : v)))));
  const o = []; Object.entries(hl || {}).forEach(([k, c]) => { const [i, j] = k.split(',').map(Number); o.push([`${i + 1},${j + 1}`, c]); });
  for (let j = 0; j <= colHead.length; j++) o.push([`0,${j}`, 'dim']); for (let i = 1; i <= rowHead.length; i++) o.push([`${i},0`, 'dim']);
  return A.grid(label, g, { hl: o });
};

function run(s1, s2, s3) {
  const m = s1.length, n = s2.length, ok = [...Array(m + 1)].map(() => new Array(n + 1).fill(null));
  A.step(`Cell (i, j) asks: can the first ${'i'} letters of s1 and the first ${'j'} letters of s2 form the first i + j letters of s3 ("${s3}")?`, dpGrid('ok', ok, {}, ['∅', ...s1], ['∅', ...s2]));
  for (let i = 0; i <= m; i++) for (let j = 0; j <= n; j++) {
    if (!i && !j) { ok[0][0] = true; continue; }
    const a = i > 0 && ok[i - 1][j] && s1[i - 1] === s3[i + j - 1], b = j > 0 && ok[i][j - 1] && s2[j - 1] === s3[i + j - 1];
    ok[i][j] = a || b;
    if (ok[i][j] || (i + j) % 2 === 0) A.step(`(${i},${j}): s3[${i + j - 1}] = '${s3[i + j - 1]}'. ${a ? `It matches s1[${i - 1}] coming from above.` : b ? `It matches s2[${j - 1}] coming from the left.` : 'Neither direction works.'}`, dpGrid('ok', ok, { [`${i},${j}`]: ok[i][j] ? 'ok' : 'bad', ...(a ? { [`${i - 1},${j}`]: 'sel' } : {}), ...(b ? { [`${i},${j - 1}`]: 'sel' } : {}) }, ['∅', ...s1], ['∅', ...s2]));
  }
  A.step(`The bottom-right cell is ${ok[m][n]}.`, A.text('Result', String(ok[m][n]), ok[m][n] ? 'ok' : 'bad'));
}
A.scenario('Interleaves', 's1 = "aab", s2 = "db", s3 = "adabb"', () => run('aab', 'db', 'adabb'));
A.scenario('Does not interleave', 's1 = "ab", s2 = "cd", s3 = "adbc"', () => run('ab', 'cd', 'adbc'));
""",
        ),
    ],
)
