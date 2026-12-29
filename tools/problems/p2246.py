"""2246. Longest Path With Different Adjacent Characters"""

PROBLEM = dict(
    num=2246,
    slug='longest-path-with-different-adjacent-characters',
    title='Longest Path With Different Adjacent Characters',
    diff='Hard',
    topic='Tree',
    spec=r"""
A tree with root 0 is given by `parent`; `s[i]` is the letter of node `i`. Return the number of nodes on the longest path on which neighbouring nodes have different letters.

**Example**
```
parent = [-1,0,0,1,1,2], s = "abacbe" → 3
parent = [-1,0,0,0], s = "aabc"       → 3
```

**Constraints**
* up to `10^5` nodes
""",
    test=r"""
static LongestDifferentPath solution;

TEST(examples) {
    expectEqual(3, solution.longestPath({-1, 0, 0, 1, 1, 2}, "abacbe"));
    expectEqual(3, solution.longestPath({-1, 0, 0, 0}, "aabc"));
    expectEqual(1, solution.longestPath({-1}, "z"));
    expectEqual(1, solution.longestPath({-1, 0, 1}, "aaa"));
    expectEqual(5, solution.longestPath({-1, 0, 1, 0, 3}, "abcde"));
}
""",
    versions=[
        dict(
            name='Depth-first search',
            idea='Each call returns the longest chain below and joins the two best ones.',
            approach=r"""
**Recursion.** Collect the chains of all children with a different letter. The two longest ones form a path through this node.

* Time: **O(n)** — each node once.
* Space: **O(n)** — child lists and recursion depth (a chain of `10^5` nodes may need a larger stack).
""",
            code=r"""
class LongestDifferentPath {
    std::vector<std::vector<int>> children;
    int best = 0;

public:
    int longestPath(const std::vector<int>& parent, const std::string& s) {
        children = {};
        best = 0;
        for (int i = 0; i < std::ssize(parent); ++i) children.emplace_back();
        for (int i = 1; i < std::ssize(parent); ++i) children[parent[i]].push_back(i);
        chain(0, s);
        return best;
    }

private:
    int chain(int u, const std::string& s) {
        int longest = 0, second = 0;
        for (int v : children[u]) {
            int length = chain(v, s);
            if (s[u] == s[v]) continue;
            if (length > longest) {
                second = longest;
                longest = length;
            } else second = std::max(second, length);
        }
        best = std::max(best, longest + second + 1);
        return longest + 1;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(p, s, P) {
  const E = p.flatMap((x, i) => (i ? [[x, i]] : [])), D = {}; let b = 0; const G = h => A.graph('node: letter', P.map(([x, y], i) => ({ id: i, label: `${i}: ${s[i]}`, x, y })), E, { hl: { ...D, ...h } }); A.step('Ask every child for its longest chain.', G({})); const f = u => { let a = 0, c = 0; p.forEach((q, v) => { if (q !== u) return; const l = f(v); if (s[u] === s[v]) return; if (l > a) { c = a; a = l; } else c = Math.max(c, l); }); b = Math.max(b, a + c + 1); D[u] = 'ok'; A.step(`Node ${u}: chains ${a} and ${c}, path with ${a + c + 1} node${a + c ? 's' : ''}. Return ${a + 1}.`, G({ [u]: 'cur' }), A.vars({ best: b })); return a + 1; }; f(0); A.step(`Longest path: ${b} nodes.`, A.text('Result', b, 'ok'));
}
A.scenario('Equal neighbours interrupt', '6 nodes', () => run([-1, 0, 0, 1, 1, 2], 'abacbe', [[180, 30], [90, 110], [270, 110], [40, 190], [140, 190], [270, 190]]));
""",
        ),
        dict(
            name='Peel off the leaves',
            idea='Process children before parents and keep the longest chain of each node.',
            approach=r"""
**Leaves first.** Count the open children of each node. A node without open children is finished: `chain` is the length of the longest downward path that starts there. If its parent has a different letter, this chain can be joined with the best one that arrived there before; the sum is a complete path through the parent. No recursion, so deep trees are no problem.

* Time: **O(n)** — each node once.
* Space: **O(n)** — chains and counters.
""",
            code=r"""
class LongestDifferentPath {
public:
    int longestPath(const std::vector<int>& parent, const std::string& s) {
        int n = std::ssize(parent), best = 1;
        std::vector<int> open(n);
        std::vector<int> chain(n);
        for (int i = 1; i < n; ++i) ++open[parent[i]];
        std::fill(chain.begin(), chain.end(), 1);
        for (int leaf = 0; leaf < n; ++leaf) {
            if (open[leaf] != 0) continue;
            for (int u = leaf; u > 0; u = parent[u]) {
                int p = parent[u];
                open[u] = -1;  // done
                if (s[u] != s[p]) {
                    best = std::max(best, chain[p] + chain[u]);
                    chain[p] = std::max(chain[p], chain[u] + 1);
                }
                if (--open[p] > 0) break;
            }
        }
        return best;
    }
};
""",
            trace=r"""
function run(p, s, P) {
  const n = p.length, O = p.map((_, i) => p.filter(x => x === i).length), C = p.map(() => 1), D = {}, E = p.flatMap((x, i) => (i ? [[x, i]] : [])); let b = 1; const G = h => A.graph('node: letter', P.map(([x, y], i) => ({ id: i, label: `${i}: ${s[i]}`, x, y })), E, { hl: { ...D, ...h } }); A.step('Begin with the nodes that have no children.', G({}), A.arr('open children', O)); for (let l = 0; l < n; l++) { if (O[l]) continue; for (let u = l; u > 0; u = p[u]) { const q = p[u], e = s[u] === s[q]; O[u] = -1; D[u] = 'sel'; const c = C[q]; if (!e) { b = Math.max(b, C[q] + C[u]); C[q] = Math.max(C[q], C[u] + 1); } O[q]--; A.step(e ? `Node ${u} and its parent ${q} have the same letter: no connection.` : `Chain of ${C[u]} from node ${u} meets chain of ${c} at ${q}: path with ${c + C[u]} nodes.`, G({ [u]: 'cur', [q]: e ? 'bad' : 'ok' }), A.arr('chain', C, { hl: { [q]: 'cur' } }), A.vars({ best: b })); if (O[q] > 0) break; } } A.step(`Longest path: ${b} nodes.`, A.text('Result', b, 'ok'));
}
A.scenario('Equal neighbours interrupt', '6 nodes', () => run([-1, 0, 0, 1, 1, 2], 'abacbe', [[180, 30], [90, 110], [270, 110], [40, 190], [140, 190], [270, 190]]));
A.scenario('Path through the root', '5 nodes', () => run([-1, 0, 1, 0, 3], 'abcde', [[180, 30], [90, 110], [90, 190], [270, 110], [270, 190]]));
""",
        ),
    ],
)
