"""647. Palindromic Substrings"""

PROBLEM = dict(
    num=647,
    slug='palindromic-substrings',
    title='Palindromic Substrings',
    diff='Medium',
    topic='Two Pointers',
    spec=r"""
Return how many substrings of `s` are palindromes (substrings at different positions count separately).

**Example**
```
"abc" → 3,   "aaa" → 6
```

**Constraints**
* `1 <= s.length <= 1000`
""",
    test=r"""
static PalindromicSubstrings solution;

static void counts(const std::string& s, int expected) { expectEqual(expected, solution.countSubstrings(s)); }

TEST(countsTable) {
    counts("abc", 3);
    counts("aaa", 6);
    counts("a", 1);
    counts("abba", 6);
}
""",
    versions=[
        dict(
            name='Table of all substrings',
            idea='A substring is a palindrome if its ends are equal and its inner part is a palindrome.',
            approach=r"""
**DP by start and end.** `pal[i][j]` depends on `pal[i+1][j-1]`, so go through the starts from right to left. Substrings with up to two letters between equal ends need no inner part.

* Time: **O(n²)** — all pairs of start and end.
* Space: **O(n²)** — the table.
""",
            code=r"""
class PalindromicSubstrings {
public:
    int countSubstrings(const std::string& s) {
        int n = std::ssize(s), count = 0;
        std::vector<std::vector<bool>> pal(n, std::vector<bool>(n));
        for (int i = n - 1; i >= 0; --i) {
            for (int j = i; j < n; ++j) {
                pal[i][j] = s[i] == s[j] && (j - i < 3 || pal[i + 1][j - 1]);
                if (pal[i][j]) ++count;
            }
        }
        return count;
    }
};
""",
            tc='n2',
            sc='n2',
            trace=r"""
function run(s) {
  const n = s.length, P = [...Array(n)].map(() => new Array(n).fill('')); let c = 0; A.step('Rows are starts, columns are ends.', A.chars('s', s), A.grid('palindrome', P)); for (let i = n - 1; i >= 0; i--) for (let j = i; j < n; j++) { const e = s[i] === s[j], o = e && (j - i < 3 || P[i + 1][j - 1] === 1); P[i][j] = o ? 1 : 0; if (o) c++; A.step(`${s.slice(i, j + 1)}: ${!e ? 'different ends' : o ? 'palindrome' : 'the inner part is none'}.`, A.chars('s', s, { range: [i, j] }), A.grid('palindrome', P, { hl: { [`${i},${j}`]: o ? 'ok' : 'bad', ...(e && j - i > 2 ? { [`${i + 1},${j - 1}`]: 'cur' } : {}) } }), A.vars({ count: c })); } A.step(`${c} palindromic substrings.`, A.text('Result', c, 'ok'));
}
A.scenario('Even length', 'abba', () => run('abba'));
A.scenario('Odd length', 'abcba', () => run('abcba'));
""",
        ),
        dict(
            name='Expand around centres',
            idea='Expand around each of the 2n − 1 centres and count every successful expansion.',
            approach=r"""
**Centres.** For each centre (a character or the gap between two), expand while the ends match; every step of the expansion is one more
palindrome.

* Time: **O(n²)** — each centre expands at most n/2 times.
* Space: **O(1)** — a few indices.
""",
            code=r"""
class PalindromicSubstrings {
public:
    int countSubstrings(const std::string& s) {
        int count = 0;
        for (int c = 0; c < 2 * std::ssize(s) - 1; ++c) {
            int l = c / 2, r = l + c % 2;
            while (l >= 0 && r < std::ssize(s) && s[l] == s[r]) {
                ++count;
                --l;
                ++r;
            }
        }
        return count;
    }
};
""",
            trace=r"""
function run(s) {
  let count = 0;
  for (let c = 0; c < 2 * s.length - 1; c++) {
    let l = c >> 1, r = l + (c & 1); const found = [];
    while (l >= 0 && r < s.length && s[l] === s[r]) { count++; found.push(s.slice(l, r + 1)); l--; r++; }
    A.step(`Centre ${c & 1 ? `between ${c >> 1} and ${(c >> 1) + 1}` : `at ${c >> 1}`}: ${found.length ? found.map(x => `"${x}"`).join(', ') : 'no palindrome'}. Total ${count}.`, A.chars('s', s, { range: found.length ? [l + 1, r - 1] : undefined, hl: { [c >> 1]: 'cur', ...(c & 1 ? { [(c >> 1) + 1]: 'cur' } : {}) } }), A.vars({ count }));
  }
  A.step(`${count} palindromic substrings.`, A.text('Result', count, 'ok'));
}
A.scenario('abba', 's = "abba"', () => run('abba'));
""",
        ),
    ],
)
