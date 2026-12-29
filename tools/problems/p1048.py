"""1048. Longest String Chain"""

PROBLEM = dict(
    num=1048,
    slug='longest-string-chain',
    title='Longest String Chain',
    diff='Medium',
    topic='Hash Map',
    spec=r"""
`wordA` is a predecessor of `wordB` if inserting exactly one letter somewhere in `wordA` gives `wordB`. Return the length of the longest chain of words in
which each is a predecessor of the next.

**Example**
```
["a","b","ba","bca","bda","bdca"]      → 4   (a, ba, bda, bdca)
["xbc","pcxbcf","xb","cxbc","pcxbc"]   → 5
["abcd","dbqca"]                       → 1
```

**Constraints**
* up to `1000` words of length up to `16`
""",
    test=r"""
static LongestStringChain solution;

TEST(examples) {
    expectEqual(4, solution.longestStrChain({"a", "b", "ba", "bca", "bda", "bdca"}));
    expectEqual(5, solution.longestStrChain({"xbc", "pcxbcf", "xb", "cxbc", "pcxbc"}));
    expectEqual(1, solution.longestStrChain({"abcd", "dbqca"}));
}
""",
    versions=[
        dict(
            name='Compare every pair of words',
            idea='Sort by length and check for each pair with two pointers whether one is the other plus a letter.',
            approach=r"""
**Pairwise DP.** `dp[i] = 1 + max(dp[j])` over earlier words `j` that are one letter shorter and a subsequence of word `i`.

* Time: **O(n² · L)** — a two-pointer check per pair.
* Space: **O(n)** — one value per word.
""",
            code=r"""
class LongestStringChain {
public:
    int longestStrChain(const std::vector<std::string>& words) {
        std::vector<std::string> w = words;
        std::stable_sort(w.begin(), w.end(),
                         [](const std::string& a, const std::string& b) { return a.size() < b.size(); });
        std::vector<int> dp(w.size());
        int best = 0;
        for (int i = 0; i < std::ssize(w); ++i) {
            for (int j = 0; j < i; ++j)
                if (dp[j] > dp[i] && precedes(w[j], w[i])) dp[i] = dp[j];
            best = std::max(best, ++dp[i]);
        }
        return best;
    }

private:
    bool precedes(const std::string& a, const std::string& b) {
        if (std::ssize(a) + 1 != std::ssize(b)) return false;
        int i = 0;
        for (int j = 0; j < std::ssize(b) && i < std::ssize(a); ++j)
            if (a[i] == b[j]) ++i;
        return i == std::ssize(a);
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(words) {
  const w = words.slice().sort((a, b) => a.length - b.length), dp = [], pre = (a, b) => { if (a.length + 1 !== b.length) return false; let i = 0; for (const c of b) if (c === a[i]) i++; return i === a.length; };
  A.step('Sort by length and compare each word with all shorter ones.', A.arr('words', w));
  w.forEach((s, i) => { const p = w.map((_, j) => j).filter(j => j < i && pre(w[j], s)); dp.push(1 + Math.max(0, ...p.map(j => dp[j]))); A.step(`"${s}" ${p.length ? `can follow ${p.map(j => `"${w[j]}"`).join(', ')}` : 'has no predecessor'}: chain ${dp[i]}.`, A.arr('words', w, { hl: { ...Object.fromEntries(p.map(j => [j, 'sel'])), [i]: 'cur' } }), A.arr('dp', dp, { hl: { [i]: 'ok' } })); });
  A.step(`Longest chain: ${Math.max(...dp)}.`, A.text('Result', Math.max(...dp), 'ok'));
}
A.scenario('LeetCode example', '6 words', () => run(['a', 'b', 'ba', 'bca', 'bda', 'bdca']));
""",
        ),
        dict(
            name='DP with a hash map of words',
            idea='Process words from short to long; removing each letter in turn finds every possible predecessor by lookup.',
            approach=r"""
**Delete instead of insert.** Sort by length. For each word, delete each letter once and look the result up in a map from word to its longest chain. The chain for
this word is one more than the best found.

* Time: **O(n log n + n · L²)** — `L` deletions per word, each building a string of length `L`.
* Space: **O(n · L)** — the map.
""",
            code=r"""
class LongestStringChain {
public:
    int longestStrChain(const std::vector<std::string>& words) {
        std::vector<std::string> w = words;
        std::stable_sort(w.begin(), w.end(),
                         [](const std::string& a, const std::string& b) { return a.size() < b.size(); });
        MyHashMap<std::string, int> chain;
        int best = 0;
        for (const std::string& s : w) {
            int len = 1;
            for (int i = 0; i < std::ssize(s); ++i)
                len = std::max(len, chain.getOrDefault(s.substr(0, i) + s.substr(i + 1), 0) + 1);
            chain[s] = len;
            best = std::max(best, len);
        }
        return best;
    }
};
""",
            trace=r"""
function run(words) {
  const w = words.slice().sort((a, b) => a.length - b.length), m = new Map(); let best = 0; A.step('Sort by length, so predecessors come first.', A.arr('words', w));
  w.forEach((s, i) => { let len = 1, from = ''; const del = [...s].map((_, k) => s.slice(0, k) + s.slice(k + 1)); del.forEach(x => { if ((m.get(x) || 0) + 1 > len) { len = m.get(x) + 1; from = x; } }); m.set(s, len); best = Math.max(best, len); A.step(`"${s}": deleting one letter gives ${del.map(x => `"${x}"`).join(', ')}. ${from ? `"${from}" continues a chain, now ${len} long.` : 'None is known, so it starts a chain.'}`, A.arr('words', w, { hl: { [i]: 'cur', ...(from ? { [w.indexOf(from)]: 'ok' } : {}) } }), A.hashTable('longest chain ending at word', m, { hl: s })); });
  A.step(`Longest chain: ${best}.`, A.text('Result', best, 'ok'));
}
A.scenario('LeetCode example', '6 words', () => run(['a', 'b', 'ba', 'bca', 'bda', 'bdca']));
A.scenario('All five link up', '5 words', () => run(['xbc', 'pcxbcf', 'xb', 'cxbc', 'pcxbc']));
""",
        ),
    ],
)
