"""3035. Maximum Palindromes After Operations"""

PROBLEM = dict(
    num=3035,
    slug='maximum-palindromes-after-operations',
    title='Maximum Palindromes After Operations',
    diff='Medium',
    topic='Greedy',
    spec=r"""
You may swap any two characters, also between different `words`, any number of times. Return the largest number of words that can be palindromes at the same time.

**Example**
```
["abbb","ba","aa"] → 3
["abc","ab"]       → 2
["cd","ef","a"]    → 1
```

**Constraints**
* `1 <= words.length <= 1000`, `1 <= words[i].length <= 100`
""",
    test=r"""
static MaximumPalindromes solution;

TEST(examples) {
    expectEqual(3, solution.maxPalindromesAfterOperations({"abbb", "ba", "aa"}));
    expectEqual(2, solution.maxPalindromesAfterOperations({"abc", "ab"}));
    expectEqual(1, solution.maxPalindromesAfterOperations({"cd", "ef", "a"}));
    expectEqual(0, solution.maxPalindromesAfterOperations({"ab"}));
}
""",
    versions=[
        dict(
            name='Choose words with a knapsack',
            idea='Find the largest number of words whose needs fit into the available pairs.',
            approach=r"""
**Dynamic programming.** `most[p]` is the largest number of words that can be served with `p` pairs. Each word either costs `length / 2` pairs or is left out. The greedy order makes this table unnecessary, but it proves the same result.

* Time: **O(n · C)** — words times pairs.
* Space: **O(C)** — the table.
""",
            code=r"""
class MaximumPalindromes {
public:
    int maxPalindromesAfterOperations(const std::vector<std::string>& words) {
        std::vector<int> count(26);
        for (const std::string& w : words)
            for (char c : w) ++count[c - 'a'];
        int pairs = 0;
        for (int c : count) pairs += c / 2;
        std::vector<int> most(pairs + 1);
        for (const std::string& w : words)
            for (int p = pairs; p >= std::ssize(w) / 2; --p)
                most[p] = std::max(most[p], most[p - std::ssize(w) / 2] + 1);
        return most[pairs];
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(W) {
  const c = {}; [...W.join('')].forEach(x => (c[x] = (c[x] || 0) + 1)); const P = Object.values(c).reduce((a, x) => a + (x >> 1), 0), m = new Array(P + 1).fill(0); A.step(`All words together have ${P} pairs.`, A.arr('words', W), A.map('letters', c)); W.forEach((w, i) => { const d = w.length >> 1; for (let p = P; p >= d; p--) m[p] = Math.max(m[p], m[p - d] + 1); A.step(`"${w}" costs ${d} pair${d === 1 ? '' : 's'}.`, A.arr('words', W, { hl: { [i]: 'cur' } }), A.arr('most words with p pairs', m, { hl: { [P]: 'ok' } })); }); A.step(`With all ${P} pairs: ${m[P]} palindromes.`, A.text('Result', m[P], 'ok'));
}
A.scenario('All of them', '["abbb","ba","aa"]', () => run(['abbb', 'ba', 'aa']));
""",
        ),
        dict(
            name='Spend pairs on short words',
            idea='Letters can move anywhere, so only the number of equal pairs and the word lengths matter.',
            approach=r"""
**Pairs are the resource.** A palindrome of length `L` needs `L / 2` pairs of equal letters; a middle letter can be anything left over. Count the pairs in all words together and serve the shortest words first.

* Time: **O(C + n log n)** — `C` characters, then sorting the lengths.
* Space: **O(n)** — the lengths.
""",
            code=r"""
class MaximumPalindromes {
public:
    int maxPalindromesAfterOperations(const std::vector<std::string>& words) {
        std::vector<int> count(26);
        std::vector<int> need(words.size());
        for (int i = 0; i < std::ssize(words); ++i) {
            need[i] = std::ssize(words[i]) / 2;
            for (char c : words[i]) ++count[c - 'a'];
        }
        int pairs = 0, made = 0;
        for (int c : count) pairs += c / 2;
        std::sort(need.begin(), need.end());
        for (int n : need) {
            pairs -= n;
            if (pairs < 0) break;
            ++made;
        }
        return made;
    }
};
""",
            trace=r"""
function run(W) {
  const c = {}; [...W.join('')].forEach(x => (c[x] = (c[x] || 0) + 1)); let p = Object.values(c).reduce((a, x) => a + (x >> 1), 0), n = 0; A.step('Pool all letters.', A.arr('words', W), A.map('letters', c)); A.step(`They form ${p} pair${p === 1 ? '' : 's'}.`, A.map('letters', c), A.vars({ pairs: p })); const L = W.slice().sort((a, b) => a.length - b.length); for (let i = 0; i < L.length; i++) { const d = L[i].length >> 1; if (d > p) { A.step(`Length ${L[i].length} needs ${d} pair${d > 1 ? 's' : ''}, but only ${p} ${p === 1 ? 'is' : 'are'} left.`, A.arr('words by length', L, { hl: { [i]: 'bad' } }), A.vars({ pairs: p, palindromes: n })); break; } p -= d; n++; A.step(`Length ${L[i].length} needs ${d} pair${d === 1 ? '' : 's'}: possible.`, A.arr('words by length', L, { hl: { [i]: 'ok' } }), A.vars({ pairs: p, palindromes: n })); } A.step(`${n} palindrome${n === 1 ? '' : 's'}.`, A.text('Result', n, 'ok'));
}
A.scenario('All of them', '["abbb","ba","aa"]', () => run(['abbb', 'ba', 'aa']));
A.scenario('Too few pairs', '["cd","ef","a"]', () => run(['cd', 'ef', 'a']));
""",
        ),
    ],
)
