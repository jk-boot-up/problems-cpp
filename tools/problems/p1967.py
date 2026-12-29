"""1967. Number of Strings That Appear as Substrings in Word"""

PROBLEM = dict(
    num=1967,
    slug='number-of-strings-that-appear-as-substrings-in-word',
    title='Number of Strings That Appear as Substrings in Word',
    diff='Easy',
    topic='String Matching',
    spec=r"""
Return how many of the strings in `patterns` occur as a substring of `word`; equal patterns count separately.

**Example**
```
["a","abc","bc","d"], "abc"   → 3
["a","b","c"], "aaaaabbbbb"   → 2
["a","a","a"], "ab"           → 3
```

**Constraints**
* up to `100` patterns, all strings up to `100` letters
""",
    test=r"""
static CountPatternsInWord solution;

TEST(examples) {
    expectEqual(3, solution.numOfStrings({"a", "abc", "bc", "d"}, "abc"));
    expectEqual(2, solution.numOfStrings({"a", "b", "c"}, "aaaaabbbbb"));
    expectEqual(3, solution.numOfStrings({"a", "a", "a"}, "ab"));
    expectEqual(3, solution.numOfStrings({"he", "she", "hers", "his"}, "ushers"));
}
""",
    versions=[
        dict(
            name='Search each pattern',
            idea='Call contains for every pattern.',
            approach=r"""
**Library search.** For short strings, this is the best practical answer.

* Time: **O(p · |word| · m)** — `p` patterns of length up to `m`, in the worst case.
* Space: **O(1)**
""",
            code=r"""
class CountPatternsInWord {
public:
    int numOfStrings(const std::vector<std::string>& patterns, const std::string& word) {
        int count = 0;
        for (const std::string& p : patterns)
            if (word.find(p) != std::string::npos) ++count;
        return count;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(P, w) {
  let n = 0; A.step('Search each pattern in the word.', A.arr('patterns', P, { noIdx: true }), A.chars('word', w)); P.forEach((p, i) => { const k = w.indexOf(p); if (k >= 0) n++; A.step(k < 0 ? `"${p}" does not occur.` : `"${p}" is found at index ${k}.`, A.arr('patterns', P, { noIdx: true, hl: { [i]: k < 0 ? 'bad' : 'ok' } }), A.chars('word', w, { hl: k < 0 ? {} : Object.fromEntries([...p].map((_, j) => [k + j, 'ok'])) }), A.vars({ count: n })); }); A.step(`${n} patterns occur.`, A.text('Result', n, 'ok'));
}
A.scenario('Overlapping patterns', '"ushers"', () => run(['he', 'she', 'hers', 'his'], 'ushers'));
""",
        ),
        dict(
            name='Aho-Corasick automaton',
            idea='Put all patterns into a trie with failure links and read the word only once.',
            approach=r"""
**All patterns at once.** Each trie node stands for a prefix of some pattern. Its failure link leads to the longest proper suffix that is also in the trie; missing edges are replaced by the edge of the failure node. While reading the word, mark the reached nodes. A pattern occurs if its node or a node whose failure chain leads there was marked, so pass the marks along the links, deepest nodes first.

* Time: **O(L + |word|)** — `L` is the total length of the patterns, times 26 for the edges.
* Space: **O(L)** — the trie nodes.
""",
            code=r"""
class CountPatternsInWord {
public:
    int numOfStrings(const std::vector<std::string>& patterns, const std::string& word) {
        std::vector<std::vector<int>> next(1, std::vector<int>(26));  // the trie; node 0 is the root
        std::vector<int> end(patterns.size());
        for (int p = 0; p < std::ssize(patterns); ++p) {
            int node = 0;
            for (char c : patterns[p]) {
                if (next[node][c - 'a'] == 0) {
                    next[node][c - 'a'] = std::ssize(next);
                    next.emplace_back(26);
                }
                node = next[node][c - 'a'];
            }
            end[p] = node;
        }
        std::vector<int> fail(next.size());
        std::vector<int> order = {0};
        for (int i = 0; i < std::ssize(order); ++i) {
            int node = order[i];
            for (int c = 0; c < 26; ++c) {
                int child = next[node][c], shortcut = node == 0 ? 0 : next[fail[node]][c];
                if (child == 0) {
                    next[node][c] = shortcut;
                } else {
                    fail[child] = shortcut;
                    order.push_back(child);
                }
            }
        }
        std::vector<bool> reached(next.size());
        int state = 0;
        for (char c : word) {
            state = next[state][c - 'a'];
            reached[state] = true;
        }
        for (int i = std::ssize(order) - 1; i > 0; --i) {
            if (reached[order[i]]) reached[fail[order[i]]] = true;
        }
        return static_cast<int>(std::count_if(end.begin(), end.end(), [&](int e) { return reached[e]; }));
    }
};
""",
            trace=r"""
function run(P, w) {
  const N = ['']; P.forEach(p => { for (let i = 1; i <= p.length; i++) if (!N.includes(p.slice(0, i))) N.push(p.slice(0, i)); }); N.sort((a, b) => a.length - b.length); const L = N.map(x => x || 'root'), F = N.map(x => { for (let i = 1; i <= x.length; i++) if (N.includes(x.slice(i))) return N.indexOf(x.slice(i)); return 0; }), K = N.map(x => F[N.indexOf(x)]); const V = h => [A.arr('trie nodes (prefixes)', L, { noIdx: true, hl: h }), A.arr('failure link to', N.map((x, i) => (i ? L[F[i]] : '–')), { noIdx: true })]; A.step('All prefixes of the patterns form the trie.', A.arr('patterns', P, { noIdx: true }), A.arr('trie nodes (prefixes)', L, { noIdx: true })); A.step('Failure link: the longest proper suffix that is a node as well.', V({})); let s = ''; const R = {}; [...w].forEach((c, i) => { let t = s + c; while (!N.includes(t)) t = t.slice(1); const f = t !== s + c; s = t; const k = N.indexOf(s); if (k) R[k] = 'sel'; A.step(`Read ${c}: ${f ? 'follow failure links to' : 'go to'} ${L[k]}.`, A.chars('word', w, { hl: { [i]: 'cur' } }), V({ ...R, [k]: 'cur' })); }); for (let i = N.length - 1; i > 0; i--) if (R[i] && F[i]) R[F[i]] = 'sel'; const o = P.map(p => !!R[N.indexOf(p)]); A.step('Pass the marks along the failure links.', V(R)); const n = o.filter(Boolean).length; A.step(`${n} patterns occur.`, A.arr('patterns', P, { noIdx: true, hl: Object.fromEntries(o.map((x, i) => [i, x ? 'ok' : 'bad'])) }), A.text('Result', n, 'ok'));
}
A.scenario('Overlapping patterns', '"ushers"', () => run(['he', 'she', 'hers', 'his'], 'ushers'));
A.scenario('Three of four', '"abc"', () => run(['a', 'abc', 'bc', 'd'], 'abc'));
""",
        ),
    ],
)
