"""424. Longest Repeating Character Replacement"""

PROBLEM = dict(
    num=424,
    slug='longest-repeating-character-replacement',
    title='Longest Repeating Character Replacement',
    diff='Medium',
    topic='Sliding Window',
    spec=r"""
You may change at most `k` characters of `s` (uppercase letters). Return the length of the longest substring containing a single
repeated letter after the changes.

**Example**
```
s = "ABAB", k = 2 → 4,   s = "AABABBA", k = 1 → 4
```

**Constraints**
* `1 <= s.length <= 10^5`; `0 <= k <= s.length`
""",
    test=r"""
static LongestRepeatingReplacement solution;

static void lengths(const std::string& s, int k, int expected) {
    expectEqual(expected, solution.characterReplacement(s, k));
}

TEST(lengthsTable) {
    lengths("ABAB", 2, 4);
    lengths("AABABBA", 1, 4);
    lengths("A", 0, 1);
    lengths("ABCDE", 1, 2);
}
""",
    versions=[
        dict(
            name='Extend from each start',
            idea='Count letters while going right, and stop when too many must be replaced.',
            approach=r"""
**Brute force.** In a part, all letters except the most frequent one must be replaced. The largest count can be updated with each new letter.

* Time: **O(n²)** — up to `n` steps per start.
* Space: **O(1)** — 26 counters.
""",
            code=r"""
class LongestRepeatingReplacement {
public:
    int characterReplacement(const std::string& s, int k) {
        int best = 0;
        for (int start = 0; start < std::ssize(s); ++start) {
            std::vector<int> count(26);
            int most = 0;
            for (int end = start; end < std::ssize(s); ++end) {
                most = std::max(most, ++count[s[end] - 'A']);
                int length = end - start + 1;
                if (length - most > k) break;
                best = std::max(best, length);
            }
        }
        return best;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(s, k) {
  let b = 0; A.step(`At most ${k} letter${k === 1 ? '' : 's'} may be replaced.`, A.chars('s', s)); for (let i = 0; i < s.length; i++) { const C = {}; let m = 0, j = i; for (; j < s.length; j++) { C[s[j]] = (C[s[j]] || 0) + 1; m = Math.max(m, C[s[j]]); if (j - i + 1 - m > k) break; } const n = j - i > b; b = Math.max(b, j - i); A.step(`Start ${i}: ${j < s.length ? `at ${j}, too many letters differ` : 'the end is reached'}, length ${j - i}${n ? ', a new maximum' : ''}.`, A.chars('s', s, { range: [i, j - 1], hl: { [i]: 'cur', [j]: 'bad' } }), A.map('count', C), A.vars({ best: b })); } A.step(`Longest: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('One replacement', '"AABABBA"', () => run('AABABBA', 1));
A.scenario('Two replacements', '"ABAB"', () => run('ABAB', 2));
""",
        ),
        dict(
            name='Sliding window with max count',
            idea='A window is fixable if its length minus its most frequent letter count is at most k.',
            approach=r"""
**Window that never shrinks.** Track letter counts and `maxCount` (the highest count seen in any window). If
`windowLength - maxCount > k`, move the left edge by one. `maxCount` never needs to decrease: only a larger `maxCount` can produce a longer
valid window, so the window size only grows when the answer grows.

* Time: **O(n)** — each index enters and leaves once.
* Space: **O(1)** — 26 counters.
""",
            code=r"""
class LongestRepeatingReplacement {
public:
    int characterReplacement(const std::string& s, int k) {
        std::vector<int> count(26);
        int left = 0, maxCount = 0, best = 0;
        for (int right = 0; right < std::ssize(s); ++right) {
            maxCount = std::max(maxCount, ++count[s[right] - 'A']);
            if (right - left + 1 - maxCount > k) --count[s[left++] - 'A'];
            best = std::max(best, right - left + 1);
        }
        return best;
    }
};
""",
            trace=r"""
function run(s, k) {
  const cnt = {}; let left = 0, maxc = 0, best = 0;
  A.step(`A window is fine if its length minus its most common letter count is at most ${k} (the letters we would change).`, A.chars('s', s), A.vars({ k }));
  for (let r = 0; r < s.length; r++) {
    cnt[s[r]] = (cnt[s[r]] || 0) + 1; maxc = Math.max(maxc, cnt[s[r]]);
    let shrunk = false;
    if (r - left + 1 - maxc > k) { cnt[s[left]]--; left++; shrunk = true; }
    best = Math.max(best, r - left + 1);
    A.step(`Add '${s[r]}'. The window needs ${r - left + 1 - maxc + (shrunk ? 1 : 0)} change${shrunk ? `s, more than ${k}, so slide the left edge` : 's'}. Best: ${best}.`, A.chars('s', s, { range: [left, r], hl: { [r]: 'cur' } }), A.map('counts in window', cnt), A.vars({ maxCount: maxc, best }));
  }
  A.step(`Longest length: ${best}.`, A.text('Result', best, 'ok'));
}
A.scenario('k = 1', 's = "AABABBA"', () => run('AABABBA', 1));
""",
        ),
    ],
)
