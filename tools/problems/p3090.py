"""3090. Maximum Length Substring With Two Occurrences"""

PROBLEM = dict(
    num=3090,
    slug='maximum-length-substring-with-two-occurrences',
    title='Maximum Length Substring With Two Occurrences',
    diff='Easy',
    topic='Sliding Window',
    spec=r"""
Return the length of the longest substring in which each letter occurs at most twice.

**Example**
```
"bcbbbcba" → 4   ("bcba")
"aaaa"     → 2
```

**Constraints**
* `2 <= s.length <= 100`, lowercase letters
""",
    test=r"""
static MaxLengthTwoOccurrences solution;

TEST(examples) {
    expectEqual(4, solution.maximumLengthSubstring("bcbbbcba"));
    expectEqual(2, solution.maximumLengthSubstring("aaaa"));
    expectEqual(6, solution.maximumLengthSubstring("abcabc"));
}
""",
    versions=[
        dict(
            name='Extend from every start',
            idea='Start at each index and stop at the first letter that occurs a third time.',
            approach=r"""
**Brute force.** Fresh counters for each start.

* Time: **O(n²)** — formally; since a window has at most 52 letters, each start stops early.
* Space: **O(1)** — 26 counters.
""",
            code=r"""
class MaxLengthTwoOccurrences {
public:
    int maximumLengthSubstring(const std::string& s) {
        int best = 0;
        for (int i = 0; i < std::ssize(s); ++i) {
            std::vector<int> count(26);
            int j = i;
            while (j < std::ssize(s) && ++count[s[j] - 'a'] <= 2) ++j;
            best = std::max(best, j - i);
        }
        return best;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(s) {
  let b = 0; A.step('Extend from every start.', A.chars('s', s)); for (let i = 0; i < s.length; i++) { const c = {}; let j = i; while (j < s.length && (c[s[j]] = (c[s[j]] || 0) + 1) <= 2) j++; b = Math.max(b, j - i); A.step(`From ${i}: "${s.slice(i, j)}", ${j < s.length ? `then a third ${s[j]}` : 'up to the end'}.`, A.chars('s', s, { range: [i, j - 1], hl: j < s.length ? { [j]: 'bad' } : {} }), A.vars({ best: b })); } A.step(`Longest: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Many b', '"bcbbbcba"', () => run('bcbbbcba'));
""",
        ),
        dict(
            name='Shrink when a letter occurs three times',
            idea='Extend the window to the right; if the new letter is there three times, move the left end.',
            approach=r"""
**Sliding window.** Only the letter just added can break the rule. Drop letters on the left until its count is 2 again.

* Time: **O(n)** — both ends only move forward.
* Space: **O(1)** — 26 counters.
""",
            code=r"""
class MaxLengthTwoOccurrences {
public:
    int maximumLengthSubstring(const std::string& s) {
        std::vector<int> count(26);
        int best = 0;
        for (int from = 0, to = 0; to < std::ssize(s); ++to) {
            int c = s[to] - 'a';
            ++count[c];
            while (count[c] > 2) --count[s[from++] - 'a'];
            best = std::max(best, to - from + 1);
        }
        return best;
    }
};
""",
            trace=r"""
function run(s) {
  let f = 0, b = 0; const c = {}; A.step('Extend the window letter by letter.', A.chars('s', s)); for (let t = 0; t < s.length; t++) { const x = s[t], o = f; c[x] = (c[x] || 0) + 1; while (c[x] > 2) c[s[f++]]--; b = Math.max(b, t - f + 1); A.step(f > o ? `A third ${x}: drop ${f - o} letter${f - o > 1 ? 's' : ''} on the left.` : `${x} occurs ${c[x]} time${c[x] > 1 ? 's' : ''}: fine.`, A.chars('s', s, { range: [f, t], hl: { [t]: f > o ? 'bad' : 'cur' } }), A.map('count', Object.fromEntries(Object.entries(c).filter(e => e[1]))), A.vars({ length: t - f + 1, best: b })); } A.step(`Longest: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Many b', '"bcbbbcba"', () => run('bcbbbcba'));
A.scenario('Only one letter', '"aaaa"', () => run('aaaa'));
""",
        ),
    ],
)
