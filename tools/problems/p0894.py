"""894. All Possible Full Binary Trees"""

PROBLEM = dict(
    num=894,
    slug='all-possible-full-binary-trees',
    title='All Possible Full Binary Trees',
    diff='Medium',
    topic='Dynamic Programming',
    spec=r"""
In a full binary tree, every node has 0 or 2 children. Return all full binary trees with `n` nodes; all values are 0.

**Example**
```
n = 7 → 5 trees
n = 3 → [[0,0,0]]
```

**Constraints**
* `1 <= n <= 20`
""",
    test=r"""
static FullBinaryTrees solution;

TEST(examples) {
    expectEqual(5, std::ssize(solution.allPossibleFBT(7)));
    expectEqual(1, std::ssize(solution.allPossibleFBT(3)));
    expectEqual(TreeNode::toList(TreeNode::of({0, 0, 0})), TreeNode::toList(solution.allPossibleFBT(3)[0]));
    expectEqual(0, std::ssize(solution.allPossibleFBT(4)));
    expectEqual(1, std::ssize(solution.allPossibleFBT(1)));
    expectEqual(429, std::ssize(solution.allPossibleFBT(15)));
}
""",
    versions=[
        dict(
            name='Plain recursion',
            idea='Split the nodes in all ways and build the subtrees anew each time.',
            approach=r"""
**Straight from the definition.** The same sizes are requested again and again, but no table is needed.

* Time: **O(3^(n/2) + trees)** — repeated calls for equal sizes, plus the trees that are built.
* Space: **O(2^n)** — the trees.
""",
            code=r"""
class FullBinaryTrees {
public:
    std::vector<TreeNode*> allPossibleFBT(int n) {
        if (n == 1) return {new TreeNode(0)};
        std::vector<TreeNode*> trees;
        for (int left = 1; left < n - 1 && n % 2 == 1; left += 2) {
            std::vector<TreeNode*> rights = allPossibleFBT(n - 1 - left);
            for (TreeNode* l : allPossibleFBT(left)) {
                for (TreeNode* r : rights) {
                    TreeNode* root = new TreeNode(0);
                    root->left = l;
                    root->right = r;
                    trees.push_back(root);
                }
            }
        }
        return trees;
    }
};
""",
            tc='exp',
            sc='exp',
            trace=r"""
function run(n) {
  const C = {}, K = []; A.step(`How many trees have ${n} nodes?`, A.vars({ n })); const f = m => { C[m] = (C[m] || 0) + 1; if (m === 1) return 1; K.push(m); let t = 0; const p = []; for (let l = 1; l < m - 1; l += 2) { const r = f(m - 1 - l), a = f(l); t += a * r; p.push(`${l}+${m - 1 - l}: ${a} × ${r}`); } A.step(`Size ${m}: ${t} tree${t > 1 ? 's' : ''}.`, A.stack('open calls', K.slice()), A.arr('splits', p, { noIdx: true }), A.map('calls by size', C, { hl: m })); K.pop(); return t; }; const r = f(n); A.step(`Size 3 was computed ${C[3]} times.`, A.map('calls by size', C, { hl: 3 })); A.step(`${r} trees.`, A.text('Result', r, 'ok'));
}
A.scenario('Seven nodes', 'n = 7', () => run(7));
""",
        ),
        dict(
            name='Build from smaller sizes',
            idea='A full tree is a root with two smaller full trees; compute all sizes in rising order.',
            approach=r"""
**Combine subtrees.** One node is the root, the other `n - 1` are split into an odd number on the left and an odd number on the right. For even `n`, there is no tree. Lists of smaller sizes are computed once, and the trees share their subtrees, since these are never changed.

* Time: **O(2^n)** — the number of trees is a Catalan number; each takes constant time thanks to sharing.
* Space: **O(2^n)** — one root per tree.
""",
            code=r"""
class FullBinaryTrees {
public:
    std::vector<TreeNode*> allPossibleFBT(int n) {
        if (n % 2 == 0) return {};
        std::vector<std::vector<TreeNode*>> bySize;  // index k holds the size 2k + 1
        bySize.push_back({new TreeNode(0)});
        for (int k = 1; 2 * k + 1 <= n; ++k) {
            std::vector<TreeNode*> trees;
            for (int left = 0; left < k; ++left) {
                for (TreeNode* l : bySize[left]) {
                    for (TreeNode* r : bySize[k - 1 - left]) {
                        TreeNode* root = new TreeNode(0);
                        root->left = l;
                        root->right = r;
                        trees.push_back(root);
                    }
                }
            }
            bySize.push_back(std::move(trees));
        }
        return bySize.back();
    }
};
""",
            trace=r"""
function run(n) {
  const F = t => { const o = [], q = [t]; while (q.length) { const x = q.shift(); if (!x) { o.push(null); continue; } o.push(0); q.push(x[0] || null, x[1] || null); } while (o.at(-1) === null) o.pop(); return A.tree('tree', A.mkTree(o)); }; const B = [[[]]], C = { 1: 1 }; A.step('Size 1: a single node.', F([]), A.map('trees by size', C)); for (let k = 1; 2 * k + 1 <= n; k++) { const T = [], z = 2 * k + 1; for (let l = 0; l < k; l++) for (const a of B[l]) for (const b of B[k - 1 - l]) { T.push([a, b]); C[z] = T.length; A.step(`Size ${z}: ${2 * l + 1} on the left, ${2 * (k - 1 - l) + 1} on the right.`, F([a, b]), A.map('trees by size', C, { hl: z })); } B.push(T); } A.step(`${B.at(-1).length} trees with ${n} nodes.`, A.text('Result', B.at(-1).length, 'ok'));
}
A.scenario('Seven nodes', 'n = 7', () => run(7));
A.scenario('Five nodes', 'n = 5', () => run(5));
""",
        ),
    ],
)
