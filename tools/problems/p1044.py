"""1044. Longest Duplicate Substring"""

PROBLEM = dict(
    num=1044,
    slug='longest-duplicate-substring',
    title='Longest Duplicate Substring',
    diff='Hard',
    topic='String Matching',
    spec=r"""
Return the longest substring that occurs at least twice in `s` (the occurrences may overlap), or `""`.

**Example**
```
"banana" → "ana"
"abcd"   → ""
```

**Constraints**
* `2 <= s.length <= 3 * 10^4`
""",
    test=r"""
static LongestDuplicateSubstring solution;

TEST(examples) {
    expectEqual("ana", solution.longestDupSubstring("banana"));
    expectEqual("", solution.longestDupSubstring("abcd"));
    expectEqual("aaaa", solution.longestDupSubstring("aaaaa"));
    expectEqual("abc", solution.longestDupSubstring("abcxabcy"));
    expectEqual(299, std::ssize(solution.longestDupSubstring(std::string(300, 'a'))));
}
""",
    versions=[
        dict(
            name='Compare all pairs of starts',
            idea='Compute the common length of any two suffixes with dynamic programming.',
            approach=r"""
**Common prefixes.** `same[j]` is the length of the common beginning of the suffixes at `i` and `j`: one more than for `i + 1` and `j + 1` if the letters are equal. Going from right to left, one row is enough. The largest value over `i < j` is the answer.

* Time: **O(n²)** — all pairs.
* Space: **O(n)** — one row.
""",
            code=r"""
class LongestDuplicateSubstring {
public:
    std::string longestDupSubstring(const std::string& s) {
        int n = std::ssize(s), best = 0, start = 0;
        std::vector<int> same(n + 1);
        for (int i = n - 1; i >= 0; --i) {
            for (int j = i + 1; j < n; ++j) {
                same[j] = s[i] == s[j] ? same[j + 1] + 1 : 0;
                if (same[j] > best) {
                    best = same[j];
                    start = i;
                }
            }
        }
        return s.substr(start, best);
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(s) {
  const n = s.length, D = [...Array(n)].map(() => new Array(n).fill('')); let b = 0, p = 0; A.step('Cell (i, j): common length of the texts starting at i and j.', A.chars('s', s), A.grid('common length', D)); for (let i = n - 2; i >= 0; i--) { const hl = {}; for (let j = i + 1; j < n; j++) { D[i][j] = s[i] === s[j] ? (D[i + 1]?.[j + 1] || 0) + 1 : 0; if (D[i][j]) hl[`${i},${j}`] = 'cur'; if (D[i][j] > b) { b = D[i][j]; p = i; hl[`${i},${j}`] = 'ok'; } } A.step(`Compare the text from ${i} ('${s[i]}') with all later ones.`, A.chars('s', s, { hl: { [i]: 'cur' } }), A.grid('common length', D, { hl }), A.vars({ best: s.slice(p, p + b) || '–' })); } A.step(`Longest: "${s.slice(p, p + b)}".`, A.text('Result', s.slice(p, p + b) || '""', 'ok'));
}
A.scenario('Overlapping copies', '"banana"', () => run('banana'));
""",
        ),
        dict(
            name='Binary search with a rolling hash',
            idea='If a length occurs twice, all shorter ones do too; test each length with a rolling hash.',
            approach=r"""
**Search the length.** For a length, slide a window over `s` and update a hash value: remove the first letter, append the next. Equal hashes may be a chance hit, so compare the texts with all earlier starts of this hash. A 61-bit prime makes chance hits practically impossible.

* Time: **O(n log n)** — on average; one linear pass per tested length, with one text comparison for the hit.
* Space: **O(n)** — the hash values of a pass.
""",
            code=r"""
class LongestDuplicateSubstring {
    static constexpr long long MOD = (1LL << 61) - 1;
    static constexpr long long BASE = 911;

public:
    std::string longestDupSubstring(const std::string& s) {
        int lo = 0, hi = std::ssize(s) - 1, start = 0;
        while (lo < hi) {
            int length = lo + (hi - lo + 1) / 2, at = duplicate(s, length);
            if (at < 0) {
                hi = length - 1;
            } else {
                lo = length;
                start = at;
            }
        }
        return s.substr(start, lo);
    }

private:
    int duplicate(const std::string& s, int length) {
        MyHashMap<long long, std::vector<int>> starts;
        long long hash = 0, power = 1;
        for (int i = 0; i < length; ++i) power = times(power, BASE);
        for (int i = 0; i < std::ssize(s); ++i) {
            hash = (times(hash, BASE) + s[i]) % MOD;
            if (i >= length) hash = (hash - times(power, s[i - length]) + MOD) % MOD;
            if (i < length - 1) continue;
            int from = i - length + 1;
            std::vector<int>& same = starts[hash];
            for (int other : same) {
                if (s.compare(from, length, s, other, length) == 0) return from;
            }
            same.push_back(from);
        }
        return -1;
    }

    /** a * b mod 2^61 - 1. The product needs up to 122 bits, so it is computed as a 128-bit integer. */
    static long long times(long long a, long long b) {
        __extension__ using Wide = unsigned __int128;
        const Wide product = static_cast<Wide>(a) * static_cast<Wide>(b);
        long long sum = static_cast<long long>(product & MOD) + static_cast<long long>(product >> 61);
        return sum >= MOD ? sum - MOD : sum;
    }
};
""",
            trace=r"""
function run(s) {
  let l = 0, h = s.length - 1, r = ''; A.step('Search the longest length that occurs twice.', A.chars('s', s)); while (l < h) { const m = (l + h + 1) >> 1, S = new Map(); let f = -1; A.step(`Test length ${m}.`, A.chars('s', s), A.vars({ low: l, high: h })); for (let i = 0; i + m <= s.length; i++) { const w = s.slice(i, i + m), d = S.has(w); if (d) { f = i; A.step(`"${w}" was seen at ${S.get(w)} already.`, A.chars('s', s, { hl: Object.fromEntries([...Array(m).keys()].flatMap(k => [[S.get(w) + k, 'alt'], [i + k, 'ok']])) }), A.arr('seen (as hash values)', [...S.keys()], { noIdx: true })); break; } S.set(w, i); } if (f < 0) { A.step(`No text of length ${m} occurs twice: go shorter.`, A.arr('seen (as hash values)', [...S.keys()], { noIdx: true })); h = m - 1; } else { l = m; r = s.slice(f, f + m); } } A.step(`Longest: "${r}".`, A.text('Result', r || '""', 'ok'));
}
A.scenario('Overlapping copies', '"banana"', () => run('banana'));
A.scenario('Separate copies', '"abcxabcy"', () => run('abcxabcy'));
""",
        ),
    ],
)
