"""916. Word Subsets"""

PROBLEM = dict(
    num=916,
    slug='word-subsets',
    title='Word Subsets',
    diff='Medium',
    topic='Counting',
    spec=r"""
`b` is a subset of `a` if every letter occurs in `a` at least as often as in `b`. Return all words of `words1` for which every word of `words2` is a subset.

**Example**
```
["amazon","apple","facebook","google","leetcode"], ["e","o"]   → ["facebook","google","leetcode"]
["amazon","apple","facebook","google","leetcode"], ["lc","eo"] → ["leetcode"]
```

**Constraints**
* up to `10^4` words with up to `10` letters each
""",
    test=r"""
static UniversalWords solution;

TEST(examples) {
    expectEqual({"facebook", "google", "leetcode"},
                solution.wordSubsets({"amazon", "apple", "facebook", "google", "leetcode"}, {"e", "o"}));
    expectEqual({"leetcode"},
                solution.wordSubsets({"amazon", "apple", "facebook", "google", "leetcode"}, {"lc", "eo"}));
    expectEqual({"cccbb"}, solution.wordSubsets({"acaac", "cccbb", "aacbb", "caacc", "bcbbb"}, {"c", "cc", "b"}));
}
""",
    versions=[
        dict(
            name='Test every pair',
            idea='Compare each word with each requirement separately.',
            approach=r"""
**Brute force.** The counters of `a` are computed once, those of `b` for each pair.

* Time: **O(n · m · 26)** — all pairs of words.
* Space: **O(1)** — 26 counters each.
""",
            code=r"""
class UniversalWords {
public:
    std::vector<std::string> wordSubsets(const std::vector<std::string>& words1,
                                         const std::vector<std::string>& words2) {
        std::vector<std::string> out;
        for (const std::string& a : words1) {
            bool universal = true;
            for (int i = 0; i < std::ssize(words2) && universal; ++i) universal = isSubset(words2[i], a);
            if (universal) out.push_back(a);
        }
        return out;
    }

private:
    bool isSubset(const std::string& b, const std::string& a) {
        std::vector<int> count(26);
        for (char c : a) ++count[c - 'a'];
        for (char c : b)
            if (--count[c - 'a'] < 0) return false;
        return true;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(P, Q) {
  const R = [], S = (b, a) => { const m = {}; [...a].forEach(c => (m[c] = (m[c] || 0) + 1)); return [...b].every(c => m[c]-- > 0); }; A.step('Test each word against every requirement.', A.arr('words1', P), A.arr('words2', Q)); P.forEach((a, i) => { let u = true; for (let j = 0; j < Q.length && u; j++) { u = S(Q[j], a); A.step(`Is ${Q[j]} a subset of ${a}? ${u ? 'Yes' : 'No'}.`, A.arr('words1', P, { hl: { [i]: 'cur' } }), A.arr('words2', Q, { hl: { [j]: u ? 'ok' : 'bad' } }), A.arr('universal', R, { noIdx: true })); } if (u) R.push(a); }); A.step(`${R.length} universal word${R.length === 1 ? '' : 's'}.`, A.arr('Result', R, { noIdx: true }));
}
A.scenario('A letter is needed twice', 'words2 = [c, cc, b]', () => run(['acaac', 'cccbb', 'aacbb', 'caacc', 'bcbbb'], ['c', 'cc', 'b']));
""",
        ),
        dict(
            name='Combine all requirements',
            idea='Being a superset of every word is the same as being a superset of the letterwise maximum.',
            approach=r"""
**Maximum per letter.** If one word needs two `c` and another one needs one `c`, then two are enough for both. So compute the largest demand for each letter over all words in `words2`, and compare each word of `words1` only with it.

* Time: **O(L)** — total length of all words, plus 26 comparisons per word.
* Space: **O(1)** — 26 counters.
""",
            code=r"""
class UniversalWords {
public:
    std::vector<std::string> wordSubsets(const std::vector<std::string>& words1,
                                         const std::vector<std::string>& words2) {
        std::vector<int> needed(26);
        for (const std::string& b : words2) {
            std::vector<int> count = this->count(b);
            for (int c = 0; c < 26; ++c) needed[c] = std::max(needed[c], count[c]);
        }
        std::vector<std::string> out;
        for (const std::string& a : words1)
            if (covers(this->count(a), needed)) out.push_back(a);
        return out;
    }

private:
    std::vector<int> count(const std::string& word) {
        std::vector<int> count(26);
        for (char c : word) ++count[c - 'a'];
        return count;
    }

    bool covers(const std::vector<int>& count, const std::vector<int>& needed) {
        for (int c = 0; c < 26; ++c)
            if (count[c] < needed[c]) return false;
        return true;
    }
};
""",
            trace=r"""
function run(P, Q) {
  const C = w => { const m = {}; [...w].forEach(c => (m[c] = (m[c] || 0) + 1)); return m; }, N = {}, R = []; A.step('First combine all demands.', A.arr('words2', Q)); Q.forEach((w, i) => { Object.entries(C(w)).forEach(([c, n]) => (N[c] = Math.max(N[c] || 0, n))); A.step(`${w}: raise the demand where necessary.`, A.arr('words2', Q, { hl: { [i]: 'cur' } }), A.map('needed', N)); }); P.forEach((w, i) => { const m = C(w), b = Object.keys(N).find(c => (m[c] || 0) < N[c]); if (!b) R.push(w); A.step(b ? `${w} has ${m[b] || 0} × ${b}, but needs ${N[b]}.` : `${w} covers everything.`, A.arr('words1', P, { hl: { [i]: b ? 'bad' : 'ok' } }), A.map('needed', N, { hl: b }), A.arr('universal', R, { noIdx: true })); }); A.step(`${R.length} universal word${R.length === 1 ? '' : 's'}.`, A.arr('Result', R, { noIdx: true }));
}
A.scenario('Two letters needed', 'words2 = [e, o]', () => run(['amazon', 'apple', 'facebook', 'google', 'leetcode'], ['e', 'o']));
A.scenario('A letter is needed twice', 'words2 = [c, cc, b]', () => run(['acaac', 'cccbb', 'aacbb', 'caacc', 'bcbbb'], ['c', 'cc', 'b']));
""",
        ),
    ],
)
