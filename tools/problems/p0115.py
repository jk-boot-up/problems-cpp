"""115. Distinct Subsequences"""

PROBLEM = dict(
    num=115,
    slug='distinct-subsequences',
    title='Distinct Subsequences',
    diff='Hard',
    topic='Multidimensional DP',
    spec=r"""
Return the number of distinct **subsequences** of `s` that equal `t` (the answer fits in 32 bits).

**Example**
```
s = "rabbbit", t = "rabbit" → 3
s = "babgbag", t = "bag"    → 5
```

**Constraints**
* `1 <= s.length, t.length <= 1000`
""",
    test=r"""
static DistinctSubsequences solution;

static void counts(const std::string& s, const std::string& t, int expected) {
    expectEqual(expected, solution.numDistinct(s, t));
}

TEST(countsTable) {
    counts("rabbbit", "rabbit", 3);
    counts("babgbag", "bag", 5);
    counts("abc", "abcd", 0);
    counts("aaa", "a", 3);
}
""",
    versions=[
        dict(
            name='Recursion',
            idea='Use the current letter of s for t, or skip it.',
            approach=r"""
**Direct translation.** If all letters of `t` are found, one way is complete. Equal letters allow both choices, different ones only skipping. The same pairs of rests are counted many times.

* Time: **O(2^m)** — `m` is the length of `s`.
* Space: **O(m)** — recursion depth.
""",
            code=r"""
class DistinctSubsequences {
public:
    int numDistinct(const std::string& s, const std::string& t) { return count(s, 0, t, 0); }

private:
    int count(const std::string& s, int i, const std::string& t, int j) {
        if (j == std::ssize(t)) return 1;
        if (std::ssize(s) - i < std::ssize(t) - j) return 0;
        int ways = count(s, i + 1, t, j);
        if (s[i] == t[j]) ways += count(s, i + 1, t, j + 1);
        return ways;
    }
};
""",
            tc='exp',
            sc='n',
            trace=r"""
function run(s, t) {
  let n = 0; const P = []; const V = (i, c, j) => [A.chars('s', s, { hl: { ...Object.fromEntries(P.map(k => [k, 'sel'])), [i]: c } }), A.chars('t', t, { hl: { [j]: 'cur' } }), A.vars({ found: n })]; A.step('Go through s and look for the letters of t.', V(-1, 'cur', 0)); const f = (i, j) => { if (j === t.length) { n++; A.step(`Indices ${P.join(', ')} spell ${t}.`, A.chars('s', s, { hl: Object.fromEntries(P.map(k => [k, 'ok'])) }), A.vars({ found: n })); return; } if (s.length - i < t.length - j) { A.step(`Too few letters are left for ${t.slice(j)}.`, V(-1, 'cur', j)); return; } if (s[i] === t[j]) { A.step(`${s[i]} at ${i} fits: use it or skip it.`, V(i, 'cur', j)); P.push(i); f(i + 1, j + 1); P.pop(); } f(i + 1, j); }; f(0, 0); A.step(`${n} way${n === 1 ? '' : 's'}.`, A.text('Result', n, 'ok'));
}
A.scenario('Three choices for one pair', '"rabbbit", "rabbit"', () => run('rabbbit', 'rabbit'));
A.scenario('Letters spread out', '"babgbag", "bag"', () => run('babgbag', 'bag'));
""",
        ),
        dict(
            name='1D DP',
            idea='ways[j] = number of ways to form t[..j) from the characters seen so far; a matching character adds ways[j−1].',
            approach=r"""
**Rolling DP.** `ways[0] = 1` (the empty prefix of `t`). For each character `c` of `s`, go through `j` from high to low: if `t[j-1] == c`,
then `ways[j] += ways[j-1]` (use `c` as the j-th character). Going right to left uses each `c` at most once per subsequence.

* Time: **O(m·n)** — every pair of positions.
* Space: **O(n)** — one row (n = t.length).
""",
            code=r"""
class DistinctSubsequences {
public:
    int numDistinct(const std::string& s, const std::string& t) {
        int n = std::ssize(t);
        std::vector<long long> ways(n + 1);
        ways[0] = 1;
        for (char c : s) {
            for (int j = n; j >= 1; --j) {
                if (t[j - 1] == c) ways[j] += ways[j - 1];
            }
        }
        return static_cast<int>(ways[n]);
    }
};
""",
            trace=r"""
function run(s, t) {
  const n = t.length, ways = [1, ...new Array(n).fill(0)];
  A.step(`ways[j] counts ways to build the first j letters of "${t}" from the letters of s read so far. ways[0] = 1.`, A.chars('s', s), A.arr('ways (by prefix of t)', ways));
  [...s].forEach((c, i) => {
    const hl = {};
    for (let j = n; j >= 1; j--) if (t[j - 1] === c) { ways[j] += ways[j - 1]; hl[j] = 'ok'; }
    A.step(`Read '${c}'. ${Object.keys(hl).length ? `It can extend prefixes ending before each '${c}' in t.` : `'${c}' does not occur in t.`}`, A.chars('s', s, { hl: { [i]: 'cur' } }), A.chars('t', t, { hl: Object.fromEntries(Object.keys(hl).map(j => [j - 1, 'sel'])) }), A.arr('ways (by prefix of t)', ways, { hl }));
  });
  A.step(`${ways[n]} distinct subsequences.`, A.text('Result', ways[n], 'ok'));
}
A.scenario('bag in babgbag', 's = "babgbag", t = "bag"', () => run('babgbag', 'bag'));
""",
        ),
    ],
)
