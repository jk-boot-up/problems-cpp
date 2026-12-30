"""211. Design Add and Search Words Data Structure"""

PROBLEM = dict(
    num=211,
    slug='design-add-and-search-words-data-structure',
    title='Design Add and Search Words Data Structure',
    diff='Medium',
    topic='Trie',
    spec=r"""
Design `WordDictionary`:
* `addWord(word)`: add a lowercase word;
* `search(word)`: `true` if any added word matches, where `.` matches **any one letter**.

**Example**
```
addWord("bad"); addWord("dad"); addWord("mad");
search("pad") → false; search("bad") → true; search(".ad") → true; search("b..") → true
```

**Constraints**
* `1 <= word.length <= 25`; at most 2 dots per search; at most `10^4` calls.
""",
    test=r"""
TEST(example) {
    WordDictionary d;
    d.addWord("bad");
    d.addWord("dad");
    d.addWord("mad");
    expectFalse(d.search("pad"));
    expectTrue(d.search("bad"));
    expectTrue(d.search(".ad"));
    expectTrue(d.search("b.."));
    expectFalse(d.search("b."));
    expectFalse(d.search("...."));
}
""",
    versions=[
        dict(
            name='Words by length',
            idea='Compare the pattern with all words of the same length.',
            approach=r"""
**Groups.** A point stands for exactly one letter, so only words with equal length can match. They stand in one list, which is scanned letter by letter.

* Time: **O(k · L)** — for `search` with `k` words of length `L`; `addWord` takes O(L).
* Space: **O(total letters)** — all words.
""",
            code=r"""
class WordDictionary {
    MyHashMap<int, std::vector<std::string>> byLength;

public:
    void addWord(const std::string& word) { byLength[static_cast<int>(word.size())].push_back(word); }

    bool search(const std::string& word) {
        for (const std::string& candidate : byLength.getOrDefault(static_cast<int>(word.size()), {}))
            if (matches(word, candidate)) return true;
        return false;
    }

private:
    bool matches(const std::string& pattern, const std::string& word) {
        for (int i = 0; i < std::ssize(word); ++i)
            if (pattern[i] != '.' && pattern[i] != word[i]) return false;
        return true;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(W, Q) {
  const G = {}; const M = k => A.map('words by length', Object.fromEntries(Object.entries(G).map(([a, b]) => [a, b.join(', ')])), { hl: String(k) }); A.step('Group the words by length.', M(0)); W.forEach(w => { (G[w.length] ??= []).push(w); A.step(`addWord ${w}: length ${w.length}.`, M(w.length)); }); for (const q of Q) { const L = G[q.length] || []; let hit = false; if (!L.length) A.step(`search ${q}: no word has length ${q.length}.`, M(q.length)); for (const w of L) { const k = [...q].findIndex((c, i) => c !== '.' && c !== w[i]); A.step(k < 0 ? `search ${q}: ${w} fits.` : `search ${q}: ${w} differs at ${k}.`, A.chars('pattern', q), A.chars('word', w, { hl: k < 0 ? Object.fromEntries([...w].map((_, i) => [i, 'ok'])) : { [k]: 'bad' } })); if (k < 0) { hit = true; break; } } A.step(`search ${q}: ${hit}.`, A.text('Returned', hit, hit ? 'ok' : 'bad')); }
}
A.scenario('Searches with points', 'bad, dad, me', () => run(['bad', 'dad', 'me'], ['.ad', 'd..', 'pad', 'b...']));
""",
        ),
        dict(
            name='Trie with wildcard DFS',
            idea="A trie handles exact letters directly; a '.' wildcard branches into every existing child.",
            approach=r"""
**Trie + DFS.** Insert as in a normal trie. `search(i, node)`: for a letter follow that child; for `.` try every non-null child
recursively. Succeed at the end only if the node marks a word end.

* Time: **O(L)** — per add; search is O(26^d · L) with d dots (here at most 2).
* Space: **O(total letters)** — the trie nodes.
""",
            code=r"""
class WordDictionary {
    struct Node {
        std::array<std::unique_ptr<Node>, 26> children;
        bool end = false;
    };

    Node root;

public:
    void addWord(const std::string& word) {
        Node* n = &root;
        for (char c : word) {
            std::unique_ptr<Node>& child = n->children[c - 'a'];
            if (child == nullptr) child = std::make_unique<Node>();
            n = child.get();
        }
        n->end = true;
    }

    bool search(const std::string& word) const { return search(word, 0, root); }

private:
    bool search(const std::string& word, int i, const Node& n) const {
        if (i == std::ssize(word)) return n.end;
        char c = word[i];
        if (c == '.') {
            for (const std::unique_ptr<Node>& child : n.children) {
                if (child != nullptr && search(word, i + 1, *child)) return true;
            }
            return false;
        }
        const std::unique_ptr<Node>& child = n.children[c - 'a'];
        return child != nullptr && search(word, i + 1, *child);
    }
};
""",
            trace=r"""
A.scenario('bad, dad, mad', 'addWord bad, dad, mad · search .ad, b.., pad', () => {
  let seq = 0; const root = { val: '•', id: seq++, kids: {} };
  const draw = () => { const nodes = [], edges = [], pos = {}; let x = 0; (function walk(n, d) { nodes.push(n); const ks = Object.keys(n.kids).sort(); ks.forEach(k => { edges.push([n.id, n.kids[k].id, '']); walk(n.kids[k], d + 1); }); if (!ks.length) { pos[n.id] = [40 + x * 58, 30 + d * 62]; x++; } else { const xs = ks.map(k => pos[n.kids[k].id][0]); pos[n.id] = [(Math.min(...xs) + Math.max(...xs)) / 2, 30 + d * 62]; } })(root, 0); return [nodes.map(n => ({ id: n.id, label: n.val + (n.end ? '✓' : ''), x: pos[n.id][0], y: pos[n.id][1] })), edges]; };
  const view = (hl, msg, ex = []) => { const [nodes, edges] = draw(); A.step(msg, A.graph('trie', nodes, edges, { hl, directed: true }), ...ex); };
  for (const w of ['bad', 'dad', 'mad']) { let n = root; for (const c of w) { if (!n.kids[c]) n.kids[c] = { val: c, id: seq++, kids: {} }; n = n.kids[c]; } n.end = true; }
  view({}, 'The trie after adding bad, dad and mad.');
  for (const q of ['.ad', 'b..', 'pad']) {
    const tried = {};
    const dfs = (i, n) => { if (i === q.length) return !!n.end; const c = q[i]; const kids = c === '.' ? Object.values(n.kids) : n.kids[c] ? [n.kids[c]] : []; for (const k of kids) { tried[k.id] = 'sel'; if (dfs(i + 1, k)) { tried[k.id] = 'ok'; return true; } tried[k.id] = 'bad'; } return false; };
    const r = dfs(0, root);
    view(tried, `search("${q}"): ${q.includes('.') ? 'a dot tries every child at that level. ' : ''}${r ? 'A full path to a ✓ node exists (green).' : 'Every branch fails (red), so false.'}`, [A.text('Result', String(r), r ? 'ok' : 'bad')]);
  }
});
""",
        ),
    ],
)
