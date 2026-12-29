"""1456. Maximum Number of Vowels in a Substring of Given Length"""

PROBLEM = dict(
    num=1456,
    slug='maximum-number-of-vowels-in-a-substring-of-given-length',
    title='Maximum Number of Vowels in a Substring of Given Length',
    diff='Medium',
    topic='Sliding Window',
    spec=r"""
Return the maximum number of vowels in any substring of `s` with length `k`.

**Example**
```
s = "abciiidef", k = 3 → 3,   s = "aeiou", k = 2 → 2,   s = "leetcode", k = 3 → 2
```

**Constraints**
* `1 <= k <= s.length <= 10^5`
""",
    test=r"""
static MaxVowels solution;

static void counts(const std::string& s, int k, int expected) { expectEqual(expected, solution.maxVowels(s, k)); }

TEST(countsTable) {
    counts("abciiidef", 3, 3);
    counts("aeiou", 2, 2);
    counts("leetcode", 3, 2);
    counts("rhythms", 4, 0);
}
""",
    versions=[
        dict(
            name='Count each part again',
            idea='For every start, count the vowels among the next k letters.',
            approach=r"""
**Brute force.** Neighbouring parts share `k - 1` letters, but nothing is reused.

* Time: **O(n · k)** — `k` letters per start.
* Space: **O(1)**
""",
            code=r"""
class MaxVowels {
public:
    int maxVowels(const std::string& s, int k) {
        int best = 0;
        for (int start = 0; start + k <= std::ssize(s); ++start) {
            int count = 0;
            for (int i = start; i < start + k; ++i)
                if (static_cast<int>(std::string("aeiou").find(s[i])) >= 0) ++count;
            best = std::max(best, count);
        }
        return best;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(s, k) {
  let b = 0; A.step(`Test all parts of length ${k}.`, A.chars('s', s)); for (let i = 0; i + k <= s.length; i++) { const V = [...Array(k).keys()].map(j => i + j).filter(j => 'aeiou'.includes(s[j])), n = V.length > b; b = Math.max(b, V.length); A.step(`${s.slice(i, i + k)}: ${V.length} vowel${V.length === 1 ? '' : 's'}${n ? ', a new maximum' : ''}.`, A.chars('s', s, { range: [i, i + k - 1], hl: Object.fromEntries(V.map(j => [j, n ? 'ok' : 'sel'])) }), A.vars({ best: b })); } A.step(`${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Three letters', '"abciiidef", k = 3', () => run('abciiidef', 3));
A.scenario('No vowel', '"rhythms", k = 4', () => run('rhythms', 4));
""",
        ),
        dict(
            name='Fixed sliding window',
            idea='Slide a window of size k, counting vowels that enter and leave.',
            approach=r"""
**Rolling count.** Add 1 when a vowel enters the window, subtract 1 when one leaves; track the maximum.

* Time: **O(n)** — one pass.
* Space: **O(1)** — a counter.
""",
            code=r"""
class MaxVowels {
    static int v(char c) { return static_cast<int>(std::string("aeiou").find(c)) >= 0 ? 1 : 0; }

public:
    int maxVowels(const std::string& s, int k) {
        int count = 0, best = 0;
        for (int i = 0; i < std::ssize(s); ++i) {
            count += v(s[i]);
            if (i >= k) count -= v(s[i - k]);
            best = std::max(best, count);
        }
        return best;
    }
};
""",
            trace=r"""
function run(s, k) {
  const v = c => 'aeiou'.includes(c); let cnt = 0, best = 0;
  for (let i = 0; i < s.length; i++) {
    cnt += v(s[i]); if (i >= k) cnt -= v(s[i - k]); best = Math.max(best, cnt);
    A.step(`Window ending at ${i}: ${cnt} vowel${cnt === 1 ? '' : 's'}. Best ${best}.`, A.chars('s', s, { range: [Math.max(0, i - k + 1), i], hl: Object.fromEntries([...s].map((c, t) => [t, t >= i - k + 1 && t <= i && v(c) ? 'ok' : ''])) }), A.vars({ count: cnt, best }));
  }
  A.step(`Maximum: ${best}.`, A.text('Result', best, 'ok'));
}
A.scenario('k = 3', 's = "abciiidef"', () => run('abciiidef', 3));
""",
        ),
    ],
)
