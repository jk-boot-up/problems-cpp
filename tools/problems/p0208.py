"""208. Implement Trie (Prefix Tree)"""

PROBLEM = dict(
    num=208,
    slug='implement-trie-prefix-tree',
    title='Implement Trie (Prefix Tree)',
    diff='Medium',
    topic='Trie',
    spec=r"""
Implement a **trie** (prefix tree) of lowercase words:
* `insert(word)`
* `search(word)`: `true` if `word` was inserted
* `startsWith(prefix)`: `true` if some inserted word starts with `prefix`

**Example**
```
insert("apple"); search("apple") → true; search("app") → false;
startsWith("app") → true; insert("app"); search("app") → true
```

**Constraints**
* `1 <= word.length, prefix.length <= 2000`; at most `3 * 10^4` calls.
""",
    test=r"""
TEST(example) {
    Trie t;
    t.insert("apple");
    expectTrue(t.search("apple"));
    expectFalse(t.search("app"));
    expectTrue(t.startsWith("app"));
    t.insert("app");
    expectTrue(t.search("app"));
    expectFalse(t.startsWith("b"));
}
""",
    versions=[
        dict(
            name='Sorted set of words',
            idea='All words with a common prefix stand next to each other.',
            approach=r"""
**Use the order.** A `std::set` keeps the words sorted. The first word that is not smaller than the prefix is found with `lower_bound`; if any word has the prefix, it is this one.

* Time: **O(L · log n)** — `n` words, comparisons of length `L`.
* Space: **O(total letters)** — all words are stored completely, common beginnings as well.
""",
            code=r"""
class Trie {
    std::set<std::string> words;

public:
    void insert(const std::string& word) { words.insert(word); }

    bool search(const std::string& word) { return words.contains(word); }

    bool startsWith(const std::string& prefix) {
        auto next = words.lower_bound(prefix);  // first word that is not smaller than the prefix
        return next != words.end() && next->starts_with(prefix);
    }
};
""",
            tc='logn',
            sc='n',
            trace=r"""
function run(W, Q) {
  const S = []; A.step('The set is sorted.', A.arr('words', S)); W.forEach(w => { if (!S.includes(w)) S.push(w); S.sort(); A.step(`insert ${w}.`, A.arr('words', S, { hl: { [S.indexOf(w)]: 'cur' } })); }); for (const [t, q] of Q) { if (t === 'search') { const i = S.indexOf(q); A.step(`search ${q}: ${i >= 0 ? 'found' : 'not there'}.`, A.arr('words', S, { hl: { [i]: 'ok' } }), A.text('Returned', i >= 0, i >= 0 ? 'ok' : 'bad')); } else { const i = S.findIndex(w => w >= q), o = i >= 0 && S[i].startsWith(q); A.step(i < 0 ? `startsWith ${q}: every word is smaller.` : `startsWith ${q}: the next word is ${S[i]}, ${o ? 'it fits' : 'it does not begin this way'}.`, A.arr('words', S, { hl: { [i]: o ? 'ok' : 'bad' } }), A.text('Returned', o, o ? 'ok' : 'bad')); } }
}
A.scenario('Common beginnings', 'apple, app, apt', () => run(['apple', 'app', 'apt'], [['search', 'app'], ['search', 'ap'], ['startsWith', 'ap'], ['startsWith', 'b']]));
""",
        ),
        dict(
            name='Array-of-children trie',
            idea='Each node has 26 child slots; a word is a path from the root, with an end-of-word flag on its last node.',
            approach=r"""
**Fixed child arrays.** Each node holds 26 child pointers and a boolean `end`. `insert` walks the letters, creating missing nodes,
and marks the last node. `search` and `startsWith` walk the same path; `search` also needs `end`.

* Time: **O(L)** — per operation, L being the word length.
* Space: **O(total letters)** — at most one node per inserted letter.
""",
            code=r"""
class Trie {
    struct Node {
        std::array<std::unique_ptr<Node>, 26> children;
        bool end = false;
    };

    Node root;

public:
    void insert(const std::string& word) {
        Node* n = &root;
        for (char c : word) {
            std::unique_ptr<Node>& child = n->children[c - 'a'];
            if (child == nullptr) child = std::make_unique<Node>();
            n = child.get();
        }
        n->end = true;
    }

    bool search(const std::string& word) const {
        const Node* n = walk(word);
        return n != nullptr && n->end;
    }

    bool startsWith(const std::string& prefix) const { return walk(prefix) != nullptr; }

private:
    const Node* walk(const std::string& s) const {
        const Node* n = &root;
        for (char c : s) {
            n = n->children[c - 'a'].get();
            if (n == nullptr) return nullptr;
        }
        return n;
    }
};
""",
            trace=r"""
A.scenario('apple, app, apt', 'insert apple, app, apt · search · startsWith', () => {
  let seq = 0; const root = { val: '•', left: null, right: null, id: seq++, kids: {} };
  const draw = () => { const nodes = [], edges = []; (function walk(n) { nodes.push({ id: n.id, label: n.val + (n.end ? '✓' : '') }); Object.keys(n.kids).sort().forEach(k => { edges.push([n.id, n.kids[k].id, '']); walk(n.kids[k]); }); })(root); return { nodes, edges }; };
  const place = () => { const pos = {}; let x = 0; (function walk(n, d) { const ks = Object.keys(n.kids).sort(); if (!ks.length) { pos[n.id] = [40 + x * 58, 30 + d * 62]; x++; return; } ks.forEach(k => walk(n.kids[k], d + 1)); const xs = ks.map(k => pos[n.kids[k].id][0]); pos[n.id] = [(Math.min(...xs) + Math.max(...xs)) / 2, 30 + d * 62]; })(root, 0); return pos; };
  const view = (hl, msg, extra) => { const { nodes, edges } = draw(), pos = place(); A.step(msg, A.graph('trie', nodes.map(n => ({ ...n, x: pos[n.id][0], y: pos[n.id][1] })), edges, { hl, directed: true }), ...(extra || [])); };
  view({}, 'An empty trie is just the root.');
  for (const w of ['apple', 'app', 'apt']) {
    let n = root; const path = {};
    for (const c of w) { const fresh = !n.kids[c]; if (fresh) n.kids[c] = { val: c, id: seq++, kids: {} }; n = n.kids[c]; path[n.id] = fresh ? 'ok' : 'sel'; }
    n.end = true;
    view(path, `insert("${w}"): follow existing letters (blue) and create new nodes (green). Mark the last node as the end of a word (✓).`);
  }
  const walk = s => { let n = root; const p = {}; for (const c of s) { n = n.kids[c]; if (!n) return [null, p]; p[n.id] = 'cur'; } return [n, p]; };
  for (const [op, s] of [['search', 'app'], ['search', 'ap'], ['startsWith', 'ap'], ['search', 'bat']]) {
    const [n, p] = walk(s);
    const r = op === 'search' ? !!(n && n.end) : !!n;
    view(p, `${op}("${s}"): ${!n ? 'the path breaks off, so false' : op === 'search' ? (n.end ? 'the path exists and ends at a ✓ node, so true' : 'the path exists but its last node has no ✓, so false') : 'the path exists, so true'}.`, [A.text('Result', String(r), r ? 'ok' : 'bad')]);
  }
});
""",
        ),
    ],
)
