"""1297. Maximum Number of Occurrences of a Substring"""

PROBLEM = dict(
    num=1297,
    slug='maximum-number-of-occurrences-of-a-substring',
    title='Maximum Number of Occurrences of a Substring',
    diff='Medium',
    topic='Sliding Window',
    spec=r"""
Return how often the most frequent substring occurs that has at most `maxLetters` different letters and a length between `minSize` and `maxSize`. Occurrences may overlap.

**Example**
```
"aababcaab", maxLetters = 2, minSize = 3, maxSize = 4 → 2
"aaaa", maxLetters = 1, minSize = 3, maxSize = 3      → 2
```

**Constraints**
* `1 <= s.length <= 10^5`, `1 <= minSize <= maxSize <= 26`
""",
    test=r"""
static MaxSubstringOccurrences solution;

TEST(examples) {
    expectEqual(2, solution.maxFreq("aababcaab", 2, 3, 4));
    expectEqual(2, solution.maxFreq("aaaa", 1, 3, 3));
    expectEqual(3, solution.maxFreq("aabcabcab", 2, 2, 3));
    expectEqual(0, solution.maxFreq("abcde", 2, 3, 3));
}
""",
    versions=[
        dict(
            name='Count every allowed length',
            idea='Go through all start positions and all lengths from minSize to maxSize.',
            approach=r"""
**Literal solution.** For each start, extend to `maxSize`, stop when there are too many different letters, and count every text of allowed length.

* Time: **O(n · maxSize²)** — up to `maxSize` texts per start, each hashed.
* Space: **O(n · maxSize²)** — all counted texts.
""",
            code=r"""
class MaxSubstringOccurrences {
public:
    int maxFreq(const std::string& s, int maxLetters, int minSize, int maxSize) {
        MyHashMap<std::string, int> seen;
        int best = 0;
        for (int i = 0; i < std::ssize(s); ++i) {
            int letters = 0;
            for (int j = i; j < std::ssize(s) && j < i + maxSize; ++j) {
                letters |= 1 << (s[j] - 'a');
                if (std::popcount(static_cast<unsigned>(letters)) > maxLetters) break;
                if (j - i + 1 >= minSize) best = std::max(best, ++seen[s.substr(i, j + 1 - i)]);
            }
        }
        return best;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(s, L, lo, hi) {
  const m = {}; let b = 0; A.step(`Count all substrings of length ${lo} to ${hi}.`, A.chars('s', s)); for (let i = 0; i + lo <= s.length; i++) { const t = []; for (let j = i + 1; j <= Math.min(s.length, i + hi); j++) { const w = s.slice(i, j); if (new Set(w).size > L) break; if (w.length >= lo) { m[w] = (m[w] || 0) + 1; b = Math.max(b, m[w]); t.push(w); } } A.step(`From ${i}: ${t.map(x => `"${x}"`).join(', ') || 'nothing allowed'}.`, A.chars('s', s, { hl: { [i]: t.length ? 'ok' : 'bad' } }), A.map('occurrences', m), A.vars({ best: b })); } A.step(`Most frequent: ${b} times. No longer text beats its own beginning.`, A.text('Result', b, 'ok'));
}
A.scenario('LeetCode example', '"aababcaab", sizes 3 and 4', () => run('aababcaab', 2, 3, 4));
""",
        ),
        dict(
            name='Only the smallest size matters',
            idea='Every occurrence of a longer substring contains an occurrence of its beginning, so count windows of minSize only.',
            approach=r"""
**Ignore maxSize.** The first `minSize` letters of a valid longer substring are valid too and occur at least as often. Slide a window of this fixed size, keep the counts of its letters and the number of different ones, and count the window text in a hash map if it is allowed.

* Time: **O(n · minSize)** — each window text is hashed; its size is at most 26.
* Space: **O(n · minSize)** — the counted texts.
""",
            code=r"""
class MaxSubstringOccurrences {
public:
    int maxFreq(const std::string& s, int maxLetters, int minSize, int /* maxSize */) {
        MyHashMap<std::string, int> seen;
        std::vector<int> count(128);
        int different = 0, best = 0;
        for (int i = 0; i < std::ssize(s); ++i) {
            if (count[s[i]]++ == 0) ++different;
            if (i >= minSize && --count[s[i - minSize]] == 0) --different;
            if (i >= minSize - 1 && different <= maxLetters) {
                best = std::max(best, ++seen[s.substr(i - minSize + 1, minSize)]);
            }
        }
        return best;
    }
};
""",
            trace=r"""
function run(s, L, k) {
  const m = {}; let b = 0; A.step(`Slide a window of size ${k}; at most ${L} different letters.`, A.chars('s', s)); for (let i = 0; i + k <= s.length; i++) { const w = s.slice(i, i + k), d = new Set(w).size, ok = d <= L; if (ok) { m[w] = (m[w] || 0) + 1; b = Math.max(b, m[w]); } A.step(`"${w}" has ${d} different letter${d > 1 ? 's' : ''}: ${ok ? `seen ${m[w]} time${m[w] > 1 ? 's' : ''}` : 'too many'}.`, A.chars('s', s, { range: [i, i + k - 1], hl: Object.fromEntries([...w].map((_, j) => [i + j, ok ? 'ok' : 'bad'])) }), A.map('occurrences', m), A.vars({ best: b })); } A.step(`Most frequent: ${b} times.`, A.text('Result', b, 'ok'));
}
A.scenario('LeetCode example', '"aababcaab", size 3', () => run('aababcaab', 2, 3));
A.scenario('Overlapping', '"aaaa", size 3', () => run('aaaa', 1, 3));
""",
        ),
    ],
)
