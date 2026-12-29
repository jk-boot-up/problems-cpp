"""1657. Determine if Two Strings Are Close"""

PROBLEM = dict(
    num=1657,
    slug='determine-if-two-strings-are-close',
    title='Determine if Two Strings Are Close',
    diff='Medium',
    topic='Arrays & Hashing',
    spec=r"""
Two strings are **close** if one can become the other using (1) swaps of any two characters and (2) transforming every occurrence of one
existing letter into another existing letter and vice versa. Return `true` if `word1` and `word2` are close.

**Example**
```
"abc", "bca" → true,   "a", "aa" → false,   "cabbba", "abbccc" → true
```

**Constraints**
* `1 <= length <= 10^5`; lowercase letters.
""",
    test=r"""
static CloseStrings solution;

static void checks(const std::string& a, const std::string& b, bool expected) {
    expectEqual(expected, solution.closeStrings(a, b));
}

TEST(checksTable) {
    checks("abc", "bca", true);
    checks("a", "aa", false);
    checks("cabbba", "abbccc", true);
    checks("uau", "ssx", false);
}
""",
    versions=[
        dict(
            name='Pair up the counts',
            idea='Search for each count of the first word an equal, free count of the second one.',
            approach=r"""
**Direct comparison.** The first operation makes the order of the letters unimportant, the second one lets counts change their letters. So the same letters must occur, and each count needs a partner. With 26 letters, the nested search is constant work.

* Time: **O(n)** — counting; pairing takes at most 26 · 26 steps.
* Space: **O(1)** — two arrays with 26 counters.
""",
            code=r"""
class CloseStrings {
public:
    bool closeStrings(const std::string& word1, const std::string& word2) {
        std::vector<int> a(26);
        std::vector<int> b(26);
        for (char c : word1) ++a[c - 'a'];
        for (char c : word2) ++b[c - 'a'];
        for (int i = 0; i < 26; ++i)
            if ((a[i] == 0) != (b[i] == 0)) return false;
        for (int count : a) {
            int j = 0;
            while (j < 26 && b[j] != count) ++j;
            if (j == 26) return false;
            b[j] = -1;
        }
        return true;
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(p, q) {
  const C = w => { const m = {}; for (const c of [...w].sort()) m[c] = (m[c] || 0) + 1; return m; }, a = C(p), b = C(q), K = Object.keys(a), L = Object.keys(b); A.step('Count the letters of both words.', A.map(p, a), A.map(q, b)); const m = K.find(c => !b[c]) || L.find(c => !a[c]); if (m) { A.step(`The letter ${m} occurs in only one word.`, A.map(p, a, { hl: m }), A.map(q, b, { hl: m }), A.text('Result', false, 'bad')); return; } A.step('Both words use the same letters.', A.arr('counts of the first word', Object.values(a)), A.arr('counts of the second word', Object.values(b))); const U = {}, X = Object.values(a), Y = Object.values(b); for (let i = 0; i < X.length; i++) { const j = Y.findIndex((y, k) => !U[k] && y === X[i]); A.step(j < 0 ? `${X[i]} finds no partner.` : `${X[i]} finds a partner at index ${j}.`, A.arr('counts of the first word', X, { hl: { [i]: j < 0 ? 'bad' : 'ok' } }), A.arr('counts of the second word', Y, { hl: { ...U, ...(j < 0 ? {} : { [j]: 'ok' }) } })); if (j < 0) { A.step('Not close.', A.text('Result', false, 'bad')); return; } U[j] = 'sel'; } A.step('Every count has a partner.', A.text('Result', true, 'ok'));
}
A.scenario('Close', '"cabbba" and "abbccc"', () => run('cabbba', 'abbccc'));
A.scenario('Different letters', '"uau" and "ssx"', () => run('uau', 'ssx'));
A.scenario('Different counts', '"aabb" and "aaab"', () => run('aabb', 'aaab'));
""",
        ),
        dict(
            name='Letter set + sorted counts',
            idea='Swaps and letter-relabelling preserve the set of letters and the multiset of counts; those two must match.',
            approach=r"""
**Invariants.** Swaps keep counts per letter; relabelling permutes counts among existing letters. So the strings are close iff they use the
same set of letters and their sorted count lists are equal.

* Time: **O(n)** — counting (sorting 26 counts is constant).
* Space: **O(1)** — two arrays of 26.
""",
            code=r"""
class CloseStrings {
public:
    bool closeStrings(const std::string& word1, const std::string& word2) {
        if (std::ssize(word1) != std::ssize(word2)) return false;
        std::vector<int> a(26);
        std::vector<int> b(26);
        for (char c : word1) ++a[c - 'a'];
        for (char c : word2) ++b[c - 'a'];
        for (int i = 0; i < 26; ++i) {
            if ((a[i] == 0) != (b[i] == 0)) return false;
        }
        std::sort(a.begin(), a.end());
        std::sort(b.begin(), b.end());
        return a == b;
    }
};
""",
            trace=r"""
function run(a, b) {
  const cnt = s => { const m = {}; [...s].forEach(c => (m[c] = (m[c] || 0) + 1)); return m; };
  const ca = cnt(a), cb = cnt(b);
  A.step('Count the letters of both words.', A.map('word1 counts', ca), A.map('word2 counts', cb));
  const sameSet = Object.keys(ca).sort().join('') === Object.keys(cb).sort().join('');
  A.step(sameSet ? 'Both words use the same set of letters.' : 'The letter sets differ, and relabelling can only swap existing letters.', A.text('letters', `${Object.keys(ca).sort().join('')} vs ${Object.keys(cb).sort().join('')}`, sameSet ? 'ok' : 'bad'));
  if (!sameSet) { A.step('Not close.', A.text('Result', 'false', 'bad')); return; }
  const sa = Object.values(ca).sort((x, y) => x - y), sb = Object.values(cb).sort((x, y) => x - y), ok = sa.join() === sb.join();
  A.step(`Sorted counts: [${sa}] vs [${sb}]. ${ok ? 'Equal, so relabelling can match them.' : 'Different.'}`, A.arr('word1 counts sorted', sa), A.arr('word2 counts sorted', sb), A.text('Result', String(ok), ok ? 'ok' : 'bad'));
}
A.scenario('Close', 'word1 = "cabbba", word2 = "abbccc"', () => run('cabbba', 'abbccc'));
""",
        ),
    ],
)
