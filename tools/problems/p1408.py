"""1408. String Matching in an Array"""

PROBLEM = dict(
    num=1408,
    slug='string-matching-in-an-array',
    title='String Matching in an Array',
    diff='Easy',
    topic='Trie',
    spec=r"""
Return all strings in `words` that are a substring of another word, in any order. All words are different.

**Example**
```
["mass","as","hero","superhero"] → ["as","hero"]
["leetcode","et","code"]         → ["et","code"]
["blue","green","bu"]            → []
```

**Constraints**
* up to `100` words with up to `30` letters
""",
    test=r"""
static WordsInWords solution;

TEST(examples) {
    expectEqual({"as", "hero"}, solution.stringMatching({"mass", "as", "hero", "superhero"}));
    expectEqual({"et", "code"}, solution.stringMatching({"leetcode", "et", "code"}));
    expectEqual({}, solution.stringMatching({"blue", "green", "bu"}));
}
""",
    versions=[
        dict(
            name='Compare all pairs',
            idea='Test for each word whether another one contains it.',
            approach=r"""
**Brute force.** Stop at the first word that contains it.

* Time: **O(n² · L²)** — all pairs with a simple substring search.
* Space: **O(1)** — besides the result.
""",
            code=r"""
class WordsInWords {
public:
    std::vector<std::string> stringMatching(const std::vector<std::string>& words) {
        std::vector<std::string> out;
        for (const std::string& word : words) {
            for (const std::string& other : words) {
                if (word == other || other.find(word) == std::string::npos) continue;
                out.push_back(word);
                break;
            }
        }
        return out;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(W) {
  const O = []; A.step('Compare each word with all others.', A.arr('words', W)); W.forEach((w, i) => { for (let j = 0; j < W.length; j++) { if (i === j) continue; const p = W[j].indexOf(w), o = p >= 0; A.step(`${w} in ${W[j]}: ${o ? 'yes' : 'no'}.`, A.arr('words', W, { hl: { [i]: 'cur', [j]: o ? 'ok' : 'bad' } }), A.chars('other', W[j], o ? { range: [p, p + w.length - 1], hl: Object.fromEntries([...w].map((_, k) => [p + k, 'ok'])) } : {}), A.arr('found', O, { noIdx: true })); if (o) { O.push(w); break; } } }); A.step(`${O.length} words.`, A.arr('Result', O, { noIdx: true }));
}
A.scenario('Two matches', '4 words', () => run(['mass', 'as', 'hero', 'superhero']));
""",
        ),
        dict(
            name='Trie of all suffixes',
            idea='Every substring is the beginning of a suffix; count how many suffixes pass each node.',
            approach=r"""
**Suffix trie.** Insert every suffix of every word and count the visits per node. A word occurs in itself once, so if the node at its end has more than one visit, there is another occurrence. A word cannot occur twice in itself at full length, so this one lies in another word.

* Time: **O(n · L²)** — `L` is the length of a word; it has `L` suffixes.
* Space: **O(n · L²)** — the nodes.
""",
            code=r"""
class WordsInWords {
    struct Node {
        std::array<std::unique_ptr<Node>, 26> next;
        int visits = 0;
    };

public:
    std::vector<std::string> stringMatching(const std::vector<std::string>& words) {
        Node root;
        for (const std::string& word : words) {
            for (int from = 0; from < std::ssize(word); ++from) {
                Node* node = &root;
                for (int i = from; i < std::ssize(word); ++i) {
                    std::unique_ptr<Node>& next = node->next[word[i] - 'a'];
                    if (next == nullptr) next = std::make_unique<Node>();
                    node = next.get();
                    ++node->visits;
                }
            }
        }
        std::vector<std::string> out;
        for (const std::string& word : words) {
            Node* node = &root;
            for (char c : word) node = node->next[c - 'a'].get();
            if (node->visits > 1) out.push_back(word);
        }
        return out;
    }
};
""",
            trace=r"""
function run(W) {
  const C = {}, O = []; A.step('Insert all suffixes of all words. The table shows the visits of each path in the trie.', A.arr('words', W)); W.forEach((w, k) => { for (let f = 0; f < w.length; f++) for (let i = f + 1; i <= w.length; i++) { const s = w.slice(f, i); C[s] = (C[s] || 0) + 1; } const S = [...w].map((_, f) => w.slice(f)); A.step(`${w}: insert ${S.join(', ')}.`, A.arr('words', W, { hl: { [k]: 'cur' } }), A.map('visits of the words so far', Object.fromEntries(W.map(x => [x, C[x] || 0])), { hl: w }), A.vars({ nodes: Object.keys(C).length })); }); W.forEach((w, k) => { const o = C[w] > 1; if (o) O.push(w); A.step(`${w} was visited ${C[w]} time${C[w] > 1 ? 's' : ''}: ${o ? 'it is also in another word' : 'only by itself'}.`, A.arr('words', W, { hl: { [k]: o ? 'ok' : 'bad' } }), A.arr('found', O, { noIdx: true })); }); A.step(`${O.length} words.`, A.arr('Result', O, { noIdx: true }));
}
A.scenario('Two matches', '4 words', () => run(['mass', 'as', 'hero', 'superhero']));
A.scenario('No match', '3 words', () => run(['blue', 'green', 'bu']));
""",
        ),
    ],
)
