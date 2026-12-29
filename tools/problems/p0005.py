"""5. Longest Palindromic Substring"""

PROBLEM = dict(
    num=5,
    slug='longest-palindromic-substring',
    title='Longest Palindromic Substring',
    diff='Medium',
    topic='Multidimensional DP',
    spec=r"""
Return the longest **palindromic substring** of `s`.

**Example**
```
"babad" → "bab" (or "aba"),   "cbbd" → "bb"
```

**Constraints**
* `1 <= s.length <= 1000`; digits and English letters.
""",
    test=r"""
static LongestPalindromicSubstring solution;

TEST(odd) { expectTrue(std::set<std::string>{"bab", "aba"}.contains(solution.longestPalindrome("babad"))); }

TEST(even) { expectEqual("bb", solution.longestPalindrome("cbbd")); }

TEST(whole) {
    expectEqual("racecar", solution.longestPalindrome("racecar"));
    expectEqual("a", solution.longestPalindrome("a"));
}
""",
    versions=[
        dict(
            name='DP table',
            idea='s[i..j] is a palindrome if its ends match and s[i+1..j−1] is a palindrome.',
            approach=r"""
**Interval DP.** `pal[i][j] = s[i] == s[j] && (j - i < 2 || pal[i+1][j-1])`. Fill by increasing length and remember the longest true cell.

* Time: **O(n²)** — every (i, j) pair once.
* Space: **O(n²)** — the boolean table.
""",
            code=r"""
class LongestPalindromicSubstring {
public:
    std::string longestPalindrome(const std::string& s) {
        int n = std::ssize(s), bestStart = 0, bestLen = 1;
        std::vector<std::vector<bool>> pal(n, std::vector<bool>(n));
        for (int len = 1; len <= n; ++len) {
            for (int i = 0; i + len - 1 < n; ++i) {
                int j = i + len - 1;
                pal[i][j] = s[i] == s[j] && (len < 3 || pal[i + 1][j - 1]);
                if (pal[i][j] && len > bestLen) {
                    bestLen = len;
                    bestStart = i;
                }
            }
        }
        return s.substr(bestStart, bestLen);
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

function run(s) {
  const n = s.length, pal = [...Array(n)].map(() => new Array(n).fill(null)); let bs = 0, bl = 1;
  for (let len = 1; len <= n; len++) {
    const hl = {};
    for (let i = 0; i + len - 1 < n; i++) { const j = i + len - 1; pal[i][j] = s[i] === s[j] && (len < 3 || pal[i + 1][j - 1]); hl[`${i},${j}`] = pal[i][j] ? 'ok' : 'bad'; if (pal[i][j] && len > bl) { bl = len; bs = i; } }
    A.step(`Length ${len}: s[i..j] is a palindrome when its ends match and the inside (one cell down-left) is a palindrome.`, dpGrid('pal[i][j]', pal, hl, [...s], [...s]), A.vars({ longest: `"${s.substr(bs, bl)}"` }));
  }
  A.step(`Longest: "${s.substr(bs, bl)}".`, A.text('Result', s.substr(bs, bl), 'ok'));
}
A.scenario('Odd length', 's = "babad"', () => run('babad'));
""",
        ),
        dict(
            name='Expand around centre',
            idea='Every palindrome has a centre; grow outward from each of the 2n − 1 centres while the ends match.',
            approach=r"""
**Centres.** A palindrome is centred on a character (odd length) or between two characters (even length). For each of these `2n - 1`
centres, expand `l--, r++` while `s[l] == s[r]` and keep the longest.

* Time: **O(n²)** — each centre can expand up to n/2 times.
* Space: **O(1)** — a few indices.
""",
            code=r"""
class LongestPalindromicSubstring {
public:
    std::string longestPalindrome(const std::string& s) {
        int bestStart = 0, bestLen = 0;
        for (int center = 0; center < 2 * std::ssize(s) - 1; ++center) {
            int l = center / 2, r = l + center % 2;
            while (l >= 0 && r < std::ssize(s) && s[l] == s[r]) {
                --l;
                ++r;
            }
            if (r - l - 1 > bestLen) {
                bestLen = r - l - 1;
                bestStart = l + 1;
            }
        }
        return s.substr(bestStart, bestLen);
    }
};
""",
            trace=r"""
function run(s) {
  let bs = 0, bl = 0;
  A.step(`There are ${2 * s.length - 1} centres: on each character and between each pair. Expand from each while the ends match.`, A.chars('s', s));
  for (let c = 0; c < 2 * s.length - 1; c++) {
    let l = c >> 1, r = l + (c & 1);
    while (l >= 0 && r < s.length && s[l] === s[r]) { l--; r++; }
    const len = r - l - 1, nb = len > bl;
    if (nb) { bl = len; bs = l + 1; }
    if (len > 1 || c % 3 === 0) A.step(`Centre ${c & 1 ? `between ${c >> 1} and ${(c >> 1) + 1}` : `at ${c >> 1}`}: it grows to "${s.slice(l + 1, r)}" (length ${len}).${nb ? ' New longest.' : ''}`, A.chars('s', s, { range: len ? [l + 1, r - 1] : undefined, hl: { [c >> 1]: 'cur', ...(c & 1 ? { [(c >> 1) + 1]: 'cur' } : {}) } }), A.vars({ longest: `"${s.substr(bs, bl)}"` }));
  }
  A.step(`The longest palindrome is "${s.substr(bs, bl)}".`, A.chars('s', s, { hl: Object.fromEntries([...Array(bl).keys()].map(t => [bs + t, 'ok'])) }), A.text('Result', s.substr(bs, bl), 'ok'));
}
A.scenario('Odd length', 's = "babad"', () => run('babad'));
A.scenario('Even length', 's = "abccbaz"', () => run('abccbaz'));
""",
        ),
    ],
)
