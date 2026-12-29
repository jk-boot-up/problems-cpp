"""1668. Maximum Repeating Substring"""

PROBLEM = dict(
    num=1668,
    slug='maximum-repeating-substring',
    title='Maximum Repeating Substring',
    diff='Easy',
    topic='String Matching',
    spec=r"""
Return the largest `k` for which `word` repeated `k` times is a substring of `sequence` (0 if the word does not occur).

**Example**
```
"ababc", "ab" → 2
"ababc", "ba" → 1
"ababc", "ac" → 0
```

**Constraints**
* up to `100` letters each
""",
    test=r"""
static MaximumRepeating solution;

TEST(examples) {
    expectEqual(2, solution.maxRepeating("ababc", "ab"));
    expectEqual(1, solution.maxRepeating("ababc", "ba"));
    expectEqual(0, solution.maxRepeating("ababc", "ac"));
    expectEqual(5, solution.maxRepeating("aaabaaaabaaabaaaabaaaabaaaabaaaaba", "aaaba"));
    expectEqual(3, solution.maxRepeating("baaab", "a"));
}
""",
    versions=[
        dict(
            name='Append and search',
            idea='Make the pattern longer as long as it still occurs.',
            approach=r"""
**Direct search.** If `k` repetitions occur, fewer do too, so stop at the first failure.

* Time: **O(n³ / m)** — up to `n / m` searches with a pattern of up to `n` letters.
* Space: **O(n)** — the pattern.
""",
            code=r"""
class MaximumRepeating {
public:
    int maxRepeating(const std::string& sequence, const std::string& word) {
        int k = 0;
        std::string pattern = word;
        while (sequence.find(pattern) != std::string::npos) {
            pattern += word;
            ++k;
        }
        return k;
    }
};
""",
            tc='n3',
            sc='n',
            trace=r"""
function run(s, w) {
  let p = w, k = 0; A.step('Search longer and longer patterns.', A.chars('sequence', s), A.chars('word', w)); for (;;) { const i = s.indexOf(p); A.step(i < 0 ? `"${p}" does not occur.` : `"${p}" occurs at index ${i}.`, A.chars('sequence', s, i < 0 ? {} : { range: [i, i + p.length - 1], hl: Object.fromEntries([...p].map((_, j) => [i + j, 'ok'])) }), A.chars('pattern', p, i < 0 ? { hl: { [p.length - 1]: 'bad' } } : {})); if (i < 0) break; k++; p += w; } A.step(`${k} repetition${k === 1 ? '' : 's'}.`, A.text('Result', k, k ? 'ok' : 'bad'));
}
A.scenario('Three in a row', '"abcababab"', () => run('abcababab', 'ab'));
""",
        ),
        dict(
            name='KMP and run lengths',
            idea='Find all ends of the word, then count how many of them follow each other at the right distance.',
            approach=r"""
**Two steps in one pass.** KMP tells at every index whether the word ends here. If it does, the number of repetitions ending here is one more than the number that ended `word.size()` places earlier.

* Time: **O(n + m)** — `n` letters of the sequence, `m` of the word.
* Space: **O(n + m)** — prefix function and run lengths.
""",
            code=r"""
class MaximumRepeating {
public:
    int maxRepeating(const std::string& sequence, const std::string& word) {
        int m = std::ssize(word), best = 0;
        std::vector<int> border(m);
        std::vector<int> run(sequence.size() + 1);
        for (int i = 1, k = 0; i < m; ++i) {
            while (k > 0 && word[i] != word[k]) k = border[k - 1];
            if (word[i] == word[k]) ++k;
            border[i] = k;
        }
        for (int end = 1, k = 0; end <= std::ssize(sequence); ++end) {
            char c = sequence[end - 1];
            while (k > 0 && (k == m || c != word[k])) k = border[k - 1];
            if (c == word[k]) ++k;
            if (k == m) run[end] = run[end - m] + 1;
            best = std::max(best, run[end]);
        }
        return best;
    }
};
""",
            trace=r"""
function run(s, w) {
  const m = w.length, R = new Array(s.length).fill(0); let b = 0; A.step(`Where does "${w}" end?`, A.chars('sequence', s), A.chars('word', w)); for (let i = 0; i < s.length; i++) { const o = i >= m - 1 && s.slice(i - m + 1, i + 1) === w; if (o) R[i] = (i >= m ? R[i - m] : 0) + 1; b = Math.max(b, R[i]); if (i < m - 1) continue; A.step(o ? `The word ends at ${i}: ${i >= m ? R[i - m] : 0} repetition${(i >= m ? R[i - m] : 0) === 1 ? '' : 's'} before it, so ${R[i]}.` : `No match ends at ${i}.`, A.chars('sequence', s, { range: [i - m + 1, i], hl: o ? Object.fromEntries([...Array(m).keys()].map(k => [i - k, 'ok'])) : { [i]: 'bad' } }), A.arr('run', R, { hl: { [i]: 'cur', [i >= m && o ? i - m : -1]: 'alt' } }), A.vars({ best: b })); } A.step(`${b} repetition${b === 1 ? '' : 's'}.`, A.text('Result', b, b ? 'ok' : 'bad'));
}
A.scenario('Three in a row', '"abcababab"', () => run('abcababab', 'ab'));
A.scenario('Overlapping matches', '"abaababaab"', () => run('abaababaab', 'aba'));
""",
        ),
    ],
)
