"""132. Palindrome Partitioning II"""

PROBLEM = dict(
    num=132,
    slug='palindrome-partitioning-ii',
    title='Palindrome Partitioning II',
    diff='Hard',
    topic='Multidimensional DP',
    spec=r"""
Return the minimum number of cuts needed to partition `s` so that every piece is a palindrome.

**Example**
```
"aab" → 1 ("aa" | "b"),   "a" → 0,   "ab" → 1
```

**Constraints**
* `1 <= s.length <= 2000`
""",
    test=r"""
static PalindromePartitioningII solution;

static void cuts(const std::string& s, int expected) { expectEqual(expected, solution.minCut(s)); }

TEST(cutsTable) {
    cuts("aab", 1);
    cuts("a", 0);
    cuts("ab", 1);
    cuts("abccba", 0);
    cuts("abacdc", 1);
}
""",
    versions=[
        dict(
            name='Recursion over the first part',
            idea='Cut off every palindrome at the front and solve the rest.',
            approach=r"""
**Direct translation.** The number of cuts is 1 plus the best result for the rest, or 0 if the whole rest is a palindrome. The same rests are solved many times.

* Time: **O(n · 2ⁿ)** — all ways to cut, each with palindrome tests.
* Space: **O(n)** — recursion depth.
""",
            code=r"""
class PalindromePartitioningII {
public:
    int minCut(const std::string& s) { return cuts(s, 0); }

private:
    int cuts(const std::string& s, int from) {
        if (palindrome(s, from, static_cast<int>(s.size()) - 1)) return 0;
        int best = INT_MAX;
        for (int end = from; end < std::ssize(s) - 1; ++end)
            if (palindrome(s, from, end)) best = std::min(best, 1 + cuts(s, end + 1));
        return best;
    }

    bool palindrome(const std::string& s, int i, int j) {
        while (i < j)
            if (s[i++] != s[j--]) return false;
        return true;
    }
};
""",
            tc='exp',
            sc='n',
            trace=r"""
function run(s) {
  const n = s.length, P = (i, j) => { while (i < j) if (s[i++] !== s[j--]) return false; return true; }; let c = 0; A.step('Cut off a palindrome at the front.', A.chars('s', s)); const f = (b, T) => { c++; if (P(b, n - 1)) { A.step(`${[...T, s.slice(b)].join(' | ')}: the rest is a palindrome, ${T.length} cut${T.length === 1 ? '' : 's'}.`, A.arr('parts', [...T, s.slice(b)], { hl: Object.fromEntries([...T, 0].map((_, i) => [i, 'ok'])) }), A.vars({ calls: c })); return 0; } let m = Infinity; for (let e = b; e < n - 1; e++) if (P(b, e)) { A.step(`Cut off ${s.slice(b, e + 1)} and solve ${s.slice(e + 1)}.`, A.arr('parts', [...T, s.slice(b, e + 1), s.slice(e + 1)], { hl: { [T.length]: 'cur' } }), A.vars({ calls: c })); m = Math.min(m, 1 + f(e + 1, [...T, s.slice(b, e + 1)])); } return m; }; const r = f(0, []); A.step(`${r} cut${r === 1 ? '' : 's'}.`, A.text('Result', r, 'ok'));
}
A.scenario('Two ways', '"aab"', () => run('aab'));
A.scenario('Long end part', '"abacdc"', () => run('abacdc'));
""",
        ),
        dict(
            name='Centre expansion + cut DP',
            idea='Expand around every centre; each palindrome s[l..r] offers cuts[r + 1] = cuts[l] + 1.',
            approach=r"""
**DP on prefix lengths.** `cuts[i]` = minimum pieces for `s[0..i)` minus 1 (`cuts[0] = -1`). For each centre, expand outward; every palindrome
`s[l..r]` gives `cuts[r+1] = min(cuts[r+1], cuts[l] + 1)`.

* Time: **O(n²)** — every palindrome is enumerated once from its centre.
* Space: **O(n)** — the cuts array.
""",
            code=r"""
class PalindromePartitioningII {
public:
    int minCut(const std::string& s) {
        int n = std::ssize(s);
        std::vector<int> cuts(n + 1);
        for (int i = 0; i <= n; ++i) cuts[i] = i - 1;
        for (int c = 0; c < n; ++c) {
            for (int l = c, r = c; l >= 0 && r < n && s[l] == s[r]; --l, ++r)
                cuts[r + 1] = std::min(cuts[r + 1], cuts[l] + 1);
            for (int l = c, r = c + 1; l >= 0 && r < n && s[l] == s[r]; --l, ++r)
                cuts[r + 1] = std::min(cuts[r + 1], cuts[l] + 1);
        }
        return cuts[n];
    }
};
""",
            trace=r"""
function run(s) {
  const n = s.length, cuts = [...Array(n + 1)].map((_, i) => i - 1);
  A.step('cuts[i] is the fewest cuts for the first i letters. With no palindromes longer than one letter, it would be i − 1.', A.chars('s', s), A.arr('cuts', cuts));
  for (let c = 0; c < n; c++) for (const odd of [true, false]) {
    for (let l = c, r = odd ? c : c + 1; l >= 0 && r < n && s[l] === s[r]; l--, r++) {
      if (cuts[l] + 1 < cuts[r + 1]) { cuts[r + 1] = cuts[l] + 1; A.step(`"${s.slice(l, r + 1)}" is a palindrome, so the first ${r + 1} letters need at most cuts[${l}] + 1 = ${cuts[r + 1]} cuts.`, A.chars('s', s, { range: [l, r] }), A.arr('cuts', cuts, { hl: { [r + 1]: 'ok', [l]: 'sel' } })); }
    }
  }
  A.step(`Minimum cuts: ${cuts[n]}.`, A.text('Result', cuts[n], 'ok'));
}
A.scenario('abacdc', 's = "abacdc"', () => run('abacdc'));
""",
        ),
    ],
)
