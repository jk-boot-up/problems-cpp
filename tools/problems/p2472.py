"""2472. Maximum Number of Non-overlapping Palindrome Substrings"""

PROBLEM = dict(
    num=2472,
    slug='maximum-number-of-non-overlapping-palindrome-substrings',
    title='Maximum Number of Non-overlapping Palindrome Substrings',
    diff='Hard',
    topic='Two Pointers',
    spec=r"""
Choose substrings of `s` that do not overlap, are palindromes, and have at least `k` letters. Return the largest possible number of them.

**Example**
```
"abaccdbbd", k = 3 → 2   ("aba", "dbbd")
"adbcda", k = 2    → 0
```

**Constraints**
* `1 <= k <= s.length <= 2000`
""",
    test=r"""
static NonOverlappingPalindromes solution;

TEST(examples) {
    expectEqual(2, solution.maxPalindromes("abaccdbbd", 3));
    expectEqual(0, solution.maxPalindromes("adbcda", 2));
    expectEqual(3, solution.maxPalindromes("abc", 1));
    expectEqual(2, solution.maxPalindromes("aaaaa", 2));
}
""",
    versions=[
        dict(
            name='DP over prefixes with a palindrome table',
            idea='Compute all palindromes, then the best number for every prefix.',
            approach=r"""
**Table and prefix DP.** `pal[i][j]` is true if the outer letters match and the inside is a palindrome. `best[j]` is the best for the first `j` letters: `best[j - 1]`, or `best[i] + 1` for a palindrome `i..j - 1` that is long enough.

* Time: **O(n²)** — all substrings.
* Space: **O(n²)** — the table.
""",
            code=r"""
class NonOverlappingPalindromes {
public:
    int maxPalindromes(const std::string& s, int k) {
        int n = std::ssize(s);
        std::vector<std::vector<bool>> pal(n, std::vector<bool>(n));
        std::vector<int> best(n + 1);
        for (int j = 0; j < n; ++j) {
            best[j + 1] = best[j];
            for (int i = j; i >= 0; --i) {
                pal[i][j] = s[i] == s[j] && (j - i < 2 || pal[i + 1][j - 1]);
                if (pal[i][j] && j - i + 1 >= k) best[j + 1] = std::max(best[j + 1], best[i] + 1);
            }
        }
        return best[n];
    }
};
""",
            tc='n2',
            sc='n2',
            trace=r"""
function run(s, k) {
  const n = s.length, b = [0], P = x => x === [...x].reverse().join(''); A.step('best[j] is the largest number for the first j letters.', A.chars('s', s), A.arr('best', b)); for (let j = 1; j <= n; j++) { let v = b[j - 1], g = -1; for (let i = j - k; i >= 0; i--) if (P(s.slice(i, j)) && b[i] + 1 > v) { v = b[i] + 1; g = i; } b.push(v); A.step(g < 0 ? `First ${j}: no palindrome ending here improves it. Still ${v}.` : `First ${j}: "${s.slice(g, j)}" gives best[${g}] + 1 = ${v}.`, A.chars('s', s, { hl: g < 0 ? { [j - 1]: 'cur' } : Object.fromEntries([...Array(j - g).keys()].map(i => [g + i, 'ok'])) }), A.arr('best', b, { hl: { [j]: 'cur', ...(g >= 0 ? { [g]: 'ok' } : {}) } })); } A.step(`${b[n]} palindromes.`, A.text('Result', b[n], 'ok'));
}
A.scenario('Two palindromes', '"abaccdbbd", k = 3', () => run('abaccdbbd', 3));
""",
        ),
        dict(
            name='Take the palindrome that ends first',
            idea='Only lengths k and k + 1 matter; whenever one ends here behind the last choice, take it.',
            approach=r"""
**Short ones are enough.** Removing both outer letters of a palindrome leaves a palindrome, so each long one contains one of length `k` or `k + 1`. As with intervals, always take the one that ends earliest: for each end, test these two lengths, starting behind the last chosen one.

* Time: **O(n · k)** — two checks of up to `k` letters per position.
* Space: **O(1)**
""",
            code=r"""
class NonOverlappingPalindromes {
public:
    int maxPalindromes(const std::string& s, int k) {
        int count = 0, free = 0;
        for (int end = k; end <= std::ssize(s); ++end) {
            if (!palindrome(s, end - k, end - 1, free) && !palindrome(s, end - k - 1, end - 1, free)) continue;
            ++count;
            free = end;
        }
        return count;
    }

private:
    bool palindrome(const std::string& s, int i, int j, int free) {
        if (i < free) return false;
        while (i < j && s[i] == s[j]) {
            ++i;
            --j;
        }
        return i >= j;
    }
};
""",
            trace=r"""
function run(s, k) {
  let c = 0, f = 0; const T = {}, P = x => x === [...x].reverse().join(''); A.step(`Look for palindromes of length ${k} or ${k + 1} ending at each position.`, A.chars('s', s)); for (let e = k; e <= s.length; e++) { const L = [k, k + 1].filter(z => e - z >= f), g = L.find(z => P(s.slice(e - z, e))); if (g) { for (let i = e - g; i < e; i++) T[i] = 'ok'; c++; f = e; A.step(`"${s.slice(e - g, e)}" is a palindrome: take it. The next one starts at ${f} or later.`, A.chars('s', s, { hl: T }), A.vars({ count: c })); } else A.step(L.length ? `Ending at ${e - 1}: ${L.map(z => `"${s.slice(e - z, e)}"`).join(' and ')} ${L.length > 1 ? 'are' : 'is'} no palindrome${L.length > 1 ? 's' : ''}.` : `Ending at ${e - 1}: it would overlap the last choice.`, A.chars('s', s, { hl: { ...T, [e - 1]: 'cur' } }), A.vars({ count: c })); } A.step(`${c} palindromes.`, A.text('Result', c, 'ok'));
}
A.scenario('Two palindromes', '"abaccdbbd", k = 3', () => run('abaccdbbd', 3));
A.scenario('Equal letters', '"aaaaa", k = 2', () => run('aaaaa', 2));
""",
        ),
    ],
)
