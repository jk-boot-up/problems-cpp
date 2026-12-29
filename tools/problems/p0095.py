"""95. Unique Binary Search Trees II"""

PROBLEM = dict(
    num=95,
    slug='unique-binary-search-trees-ii',
    title='Unique Binary Search Trees II',
    diff='Medium',
    topic='Backtracking',
    spec=r"""
Return all structurally unique BSTs that store exactly the values `1..n`, in any order.

**Example**
```
n = 3 → 5 trees: [1,null,2,null,3], [1,null,3,2], [2,1,3], [3,1,null,null,2], [3,2,null,1]
```

**Constraints**
* `1 <= n <= 8`
""",
    test=r"""
static UniqueBSTsII solution;

TEST(three) {
    std::set<std::vector<std::optional<int>>> shapes;
    for (TreeNode* t : solution.generateTrees(3)) shapes.insert(TreeNode::toList(t));
    expectEqual({{1, null, 2, null, 3}, {1, null, 3, 2}, {2, 1, 3}, {3, 1, null, null, 2}, {3, 2, null, 1}}, shapes);
}

TEST(catalanCounts) {
    expectEqual(1, std::ssize(solution.generateTrees(1)));
    expectEqual(14, std::ssize(solution.generateTrees(4)));
}
""",
    versions=[
        dict(
            name='Recursive generation',
            idea='For each root r, combine every left tree built from smaller values with every right tree built from larger ones.',
            approach=r"""
**Divide by the root.** `build(lo, hi)` returns all BSTs of `lo..hi`: for each root `r`, pair every tree of `build(lo, r-1)` with every tree of
`build(r+1, hi)` (subtrees are shared between results, which is fine because they are never modified).

* Time: **O(n · Cₙ)** — Cₙ (the n-th Catalan number) trees, each assembled with O(n) work.
* Space: **O(n · Cₙ)** — the trees produced.
""",
            code=r"""
class UniqueBSTsII {
public:
    std::vector<TreeNode*> generateTrees(int n) { return build(1, n); }

private:
    std::vector<TreeNode*> build(int lo, int hi) {
        std::vector<TreeNode*> out;
        if (lo > hi) {
            out.push_back(nullptr);
            return out;
        }
        for (int r = lo; r <= hi; ++r) {
            for (TreeNode* left : build(lo, r - 1)) {
                for (TreeNode* right : build(r + 1, hi)) out.push_back(new TreeNode(r, left, right));
            }
        }
        return out;
    }
};
""",
            trace=r"""
function run(n) {
  const build = (lo, hi) => { if (lo > hi) return [null]; const out = []; for (let r = lo; r <= hi; r++) for (const l of build(lo, r - 1)) for (const rt of build(r + 1, hi)) out.push({ val: r, left: l, right: rt }); return out; };
  const trees = build(1, n);
  let seq = 0; const copy = t => (t ? { val: t.val, id: seq++, left: copy(t.left), right: copy(t.right) } : null);
  A.step(`Every value 1..${n} takes a turn as the root; smaller values form the left subtree and larger ones the right.`, A.vars({ trees: trees.length }));
  trees.forEach((t, i) => A.step(`Tree ${i + 1} of ${trees.length}: root ${t.val}.`, A.tree(`tree ${i + 1}`, copy(t), { hl: { [seq - (function c(x) { return x ? 1 + c(x.left) + c(x.right) : 0; })(t)]: 'cur' } })));
}
A.scenario('n = 3', 'five trees', () => run(3));
""",
        ),
        dict(
            name='Insert the largest number',
            idea='Create the trees for n from those for n - 1.',
            approach=r"""
**Bottom-up.** The largest number can only be the root or lie on the way that always goes to the right. At each place of this way, it replaces the old subtree, which becomes its left child. Only the nodes above the new one are copied; all other parts are shared by several trees.

* Time: **O(n · Cₙ)** — `Cₙ` trees (Catalan number), each with up to `n` copied nodes.
* Space: **O(n · Cₙ)** — the trees.
""",
            code=r"""
class UniqueBSTsII {
public:
    std::vector<TreeNode*> generateTrees(int n) {
        std::vector<TreeNode*> trees;
        trees.push_back(nullptr);
        for (int x = 1; x <= n; ++x) {
            std::vector<TreeNode*> larger;
            for (TreeNode* tree : trees) {
                int places = 1;
                for (TreeNode* node = tree; node != nullptr; node = node->right) ++places;
                for (int depth = 0; depth < places; ++depth) larger.push_back(insert(tree, depth, x));
            }
            trees = std::move(larger);
        }
        return trees;
    }

private:
    TreeNode* insert(TreeNode* tree, int depth, int x) {
        TreeNode* node = new TreeNode(depth == 0 ? x : tree->val);
        node->left = depth == 0 ? tree : tree->left;
        if (depth > 0) node->right = insert(tree->right, depth - 1, x);
        return node;
    }
};
""",
            tc='exp',
            sc='exp',
            trace=r"""
function run(n) {
  let T = [null]; const C = (t, d, x) => { const y = A.node(d ? t.val : x); y.left = d ? t.left : t; y.right = d ? C(t.right, d - 1, x) : null; return y; }; A.step('Begin with the empty tree.', A.vars({ trees: 1 })); for (let x = 1; x <= n; x++) { const L = []; for (const t of T) { let p = 1; for (let y = t; y; y = y.right) p++; for (let d = 0; d < p; d++) { const r = C(t, d, x); L.push(r); let w = r; for (let k = 0; k < d; k++) w = w.right; A.step(d ? `${x} on the right way at depth ${d}.` : `${x} becomes the root.`, t ? A.tree('before', t) : A.text('before', 'empty tree', 'ok'), A.tree('after', r, { hl: { [w.id]: 'ok' } }), A.vars({ 'new trees': L.length })); } } T = L; } A.step(`${T.length} trees.`, T.slice(0, 5).map((t, i) => A.tree(`tree ${i + 1}`, t)));
}
A.scenario('Three numbers', 'n = 3', () => run(3));
""",
        ),
    ],
)
